"""Tests for the setting l4_after_l3: no L4 way in the walk, and the L4 check after an overall level of L3 (l4_check.py).
Scripted LLMs only: no real model call is made here."""
from __future__ import annotations

import json
import re
from collections import Counter
from pathlib import Path

import l4_check
import model
import overall_level
import traverse
from traverse import DEFAULT_TRAVERSAL, STEPS, STEPS_L4, Graph, split_clauses
from utils import load_kg, load_scenarios, reader_blocks

ROOT = Path(__file__).resolve().parents[1]
KG = load_kg()
READER = reader_blocks(KG)
LP = {s["id"]: s for s in load_scenarios(ROOT / "data/raw/scenarios_loop_LP.json")}
CFG = {**DEFAULT_TRAVERSAL, "width": 20, "depth": 1, "level_v2": True}
ON = {**CFG, "l4_after_l3": True}


class ScriptedLLM:
    model, backend = "mock", "mock"

    def __init__(self, script):
        self.script = script
        self.calls = 0
        self.cache_hits = 0
        self.asks_by_step: Counter = Counter()
        self.prompts: list[tuple[str, str]] = []

    def ask(self, prompt: str, step: str = "other") -> str:
        self.asks_by_step[step] += 1
        self.calls += 1
        self.prompts.append((step, prompt))
        return self.script(prompt)


def graph_of(sid: str) -> dict:
    return model.subgraph_from_code(LP[sid]["code"], KG, sid)


def walk_script(prompt: str) -> str:
    """The walk: every candidate edge is kept, every level way is shown on clause 1, nothing else applies."""
    if "Candidate edges of this concept" in prompt:
        ids = re.findall(r"^- ((?:mis|err|pre|par|lvl):\S+) \|", prompt, re.M)
        return "\n".join(f"{{{e} (Score: {1 / len(ids):.3f})}}" for e in ids)
    if "Way:" in prompt:
        return "Label: shown\nClauses: 1\nConfidence: 0.9"
    if "Edges (each with its wrong rule and the right rule)" in prompt:
        return "\n".join(f"{e} | not applied | clauses: none | confidence: 0.9" for e in re.findall(r"^- ((?:mis|err):\S+) \|", prompt, re.M))
    return "Label: not applied\nClauses: none\nConfidence: 0.9"


def offered(prompt: str) -> list[tuple[str, str, str]]:
    """(number, concept, way) of the ways the L4 question offers (the worked example is left out)."""
    body = prompt.split("\nExample.")[0]
    return re.findall(r"^- (w\d+) \| concept (\S+) \| way ([^|]+?) \|", body, re.M)


def l4_script(beyond: dict[tuple[str, str], tuple[str, float, str]], default: str = "not shown"):
    """beyond: (concept, way) -> (clauses, confidence, new thing). Every other way gets ``default``."""
    def script(prompt: str) -> str:
        lines = []
        for no, concept, way in offered(prompt):
            if (concept, way) in beyond:
                cl, conf, new = beyond[(concept, way)]
                lines.append(f"{no} | beyond | clauses: {cl} | confidence: {conf} | new: {new}")
            elif default == "within":
                lines.append(f"{no} | within | clauses: 1 | confidence: 0.9 | new: none")
            else:
                lines.append(f"{no} | not shown | clauses: none | confidence: 0.9 | new: none")
        return "\n".join(lines)
    return script


def run_check(sid: str, script, base: str = "L3", comps: dict | None = None, evidence: list | None = None):
    sc = LP[sid]
    diag = {"clauses": split_clauses(sc["answer"]), "evidence": evidence or []}
    comps = comps or {"for_loop": "L3", "loop_body": "L3"}
    llm = ScriptedLLM(script)
    by = "held mistake" if base == "L0" else "largest share"
    return l4_check.check(sc, graph_of(sid), diag, comps, base, by, ON, llm, READER), llm


def clause_no(sid: str, words: str) -> int:
    return next(i + 1 for i, c in enumerate(split_clauses(LP[sid]["answer"])) if words in c)


# ---------------------------------------------------------------- the setting and the walk

def test_off_is_unchanged_and_the_model_is_asked_in_two_places():
    assert DEFAULT_TRAVERSAL["l4_after_l3"] is False
    assert STEPS == ("prune", "label") and STEPS_L4 == ("prune", "label", "l4_check") and l4_check.STEP == STEPS_L4[-1]
    sg = graph_of("LP19")
    assert any(e["level"] == "L4" for e in Graph(sg).edge_by_id.values() if e["id"].startswith("lvl:"))     # off: L4 ways are edges of the walk
    llm = ScriptedLLM(walk_script)
    d = traverse.traverse(sg, LP["LP19"], CFG, llm, [])
    assert "l4_after_l3" not in d["settings"] and set(d["llm_calls_by_step"]) == set(STEPS)
    assert any(v["level"] == "L4" for v in d["levels"].values())


def test_on_no_l4_way_in_the_walk_and_levels_are_at_most_l3():
    sg = graph_of("LP19")
    g = Graph(sg, skip_l4=True)
    assert not any(e["level"] == "L4" for e in g.edge_by_id.values() if e["id"].startswith("lvl:"))
    l4_rules = {w["exact_rule"] for le in sg["level_edges"] if le["level"] == "L4" for w in le["ways"] if w.get("exact_rule")}
    l3_rules = {w["exact_rule"] for le in sg["level_edges"] if le["level"] == "L3" for w in le["ways"] if w.get("exact_rule")}
    llm = ScriptedLLM(walk_script)
    d = traverse.traverse(sg, LP["LP19"], ON, llm, [])
    assert d["settings"]["l4_after_l3"] is True
    assert set(llm.asks_by_step) <= set(STEPS)                      # the walk itself still asks in two places only
    for _, p in llm.prompts:
        assert "@L4#" not in p and not any(r in p for r in l4_rules - l3_rules)
    assert d["levels"] and all(v["level"] <= "L3" for v in d["levels"].values())
    assert not any(c.get("level") == "L4" for c in d["evidence"])


def test_the_walk_is_deterministic_with_the_setting_on():
    runs = [json.dumps(traverse.traverse(graph_of("LP17"), LP["LP17"], ON, ScriptedLLM(walk_script), []), sort_keys=True) for _ in range(2)]
    assert runs[0] == runs[1]


# ---------------------------------------------------------------- the scope and what is new

def test_question_scope_and_new_kinds():
    s19 = l4_check.question_scope(LP["LP19"]["code"], LP["LP19"]["question"], READER)
    s16 = l4_check.question_scope(LP["LP16"]["code"], LP["LP16"]["question"], READER)
    assert "{" not in s19.elements and "{" in s16.elements and "for_loop" in s19.concepts
    new = lambda text, sid, s: l4_check.new_kinds(text, s, LP[sid]["code"], LP[sid]["question"], READER)   # noqa: E731
    assert new("If I wanted more than one statement repeated I would add braces", "LP19", s19) == ["code construct { }"]
    assert new("If I wanted more than one statement repeated I would add braces", "LP16", s16) == []     # the question gives the braces
    assert new("Without braces a for loop repeats only the one statement right after its header", "LP19", s19) == []   # named as absent
    assert new("it prints 2 and 4", "LP19", s19) == []                                                   # trace values are never new
    assert new("Then the two println lines print 5 and 5", "LP19", s19) == []                            # "print" in plain English
    assert new("because Java is case-sensitive: there is no package called system", "LP17", s19) == []
    assert "code token +=" in new("i += 2) System.out.println(i)", "LP19", s19)
    assert new("for negative n nothing is printed", "LP19", s19) == ["input condition negative"]
    assert new("a silent logic error whenever a braceless loop is followed by indented lines", "LP17", s19) == ["generalization whenever"]


# ---------------------------------------------------------------- the check

def test_not_run_below_l3():
    rec, llm = run_check("LP19", l4_script({}), base="L2")
    assert rec["run"] is False and rec["final"] == "L2" and rec["by"] == "largest share" and not llm.prompts


def test_not_run_with_a_held_mistake():
    rec, llm = run_check("LP19", l4_script({}), base="L0")
    assert rec["run"] is False and rec["final"] == "L0" and rec["by"] == "held mistake" and not llm.prompts
    assert l4_check.summary(rec) == "not run"


def test_beyond_with_something_new_gives_l4():
    k = clause_no("LP19", "I would add braces")
    rec, llm = run_check("LP19", l4_script({("loop_body", "predict a change"): (str(k), 0.8, "adds braces to repeat two statements")}, default="within"))
    assert [s for s, _ in llm.prompts] == ["l4_check"]            # one question for the whole answer
    assert rec["run"] and rec["final"] == "L4" and rec["by"] == "L4 check"
    row = next(r for r in rec["ways"] if r["counts"])
    assert (row["concept"], row["way"], row["clauses"], row["new_kinds"]) == ("loop_body", "predict a change", [k], ["code construct { }"])
    assert l4_check.summary(rec) == f"L4 by loop_body predict a change c{k}: adds braces to repeat two statements"
    assert sum(r["counts"] for r in rec["ways"]) == 1 and all(r["why"] for r in rec["ways"])


def test_every_l4_way_of_every_component_is_offered_without_pruning():
    sg = graph_of("LP19")
    _, llm = run_check("LP19", l4_script({}))
    want = [(w["concept"], w["way"]) for w in l4_check.l4_ways(sg, ["for_loop", "loop_body"])]
    assert [(c, w) for _, c, w in offered(llm.prompts[0][1])] == want and len(want) >= 6
    assert {c for c, _ in want} == {"for_loop", "loop_body"}
    assert {"predict a change", "diagnose an error", "transfer to a new program"} <= {w for _, w in want}


def test_beyond_but_nothing_new_is_treated_as_within():
    # LP16-type: the question itself gives the braces; the model says beyond and names the braces
    rec, _ = run_check("LP16", l4_script({("loop_body", "predict a change"): ("1, 2", 0.9, "braces around the two lines")}))
    row = next(r for r in rec["ways"] if r["label"] == "beyond")
    assert rec["final"] == "L3" and rec["by"] == "largest share" and row["counts"] is False and "treated as within" in row["why"]
    assert l4_check.summary(rec) == "no L4"


def test_a_generalization_gives_l4():
    k = clause_no("LP17", "whenever a braceless loop")
    rec, _ = run_check("LP17", l4_script({("for_loop", "diagnose an error"): (str(k), 0.9, "a rule for every braceless loop")}))
    row = next(r for r in rec["ways"] if r["counts"])
    assert rec["final"] == "L4" and row["new_kinds"] == ["generalization whenever"]


def test_trace_values_are_never_new():
    k = clause_no("LP16", "it prints 2 and 4")
    rec, _ = run_check("LP16", l4_script({("for_loop", "predict a change"): (str(k), 0.9, "the new output 2 and 4")}))
    assert rec["final"] == "L3" and not any(r["counts"] for r in rec["ways"])


def test_low_confidence_or_only_misconception_clauses_do_not_count():
    k = clause_no("LP19", "I would add braces")
    rec, _ = run_check("LP19", l4_script({("loop_body", "predict a change"): (str(k), 0.6, "adds braces")}))
    assert rec["final"] == "L3" and "confidence" in next(r for r in rec["ways"] if r["label"] == "beyond")["why"]
    held = [{"kind": "misconception", "label": "held", "clauses": [k]}]
    rec, _ = run_check("LP19", l4_script({("loop_body", "predict a change"): (str(k), 0.9, "adds braces")}), evidence=held)
    assert rec["final"] == "L3" and "held misconception" in next(r for r in rec["ways"] if r["label"] == "beyond")["why"]
    rec, _ = run_check("LP19", l4_script({("loop_body", "predict a change"): ("none", 0.9, "adds braces")}))
    assert rec["final"] == "L3"


def test_one_counting_way_is_enough():
    k = clause_no("LP19", "I would add braces")
    comps = {"for_loop": "L3", "increment_operators": "L3", "loop_body": "L2", "loop_control": "L3"}
    rec, _ = run_check("LP19", l4_script({("loop_control", "predict a change"): (str(k), 0.9, "adds braces")}, default="within"), comps=comps)
    assert rec["final"] == "L4" and sum(r["counts"] for r in rec["ways"]) == 1
    assert {r["concept"] for r in rec["ways"]} == set(comps)


def test_the_check_is_deterministic_and_a_bad_reply_is_not_shown():
    k = clause_no("LP19", "I would add braces")
    script = l4_script({("loop_body", "predict a change"): (str(k), 0.8, "adds braces")})
    a, b = run_check("LP19", script)[0], run_check("LP19", script)[0]
    assert json.dumps(a, sort_keys=True) == json.dumps(b, sort_keys=True)
    rec, _ = run_check("LP19", lambda p: "I think the answer is beyond the question.")
    assert rec["final"] == "L3" and all(r["label"] == "not shown" for r in rec["ways"])


def test_overall_level_rule_is_untouched():
    assert overall_level.overall_level({"a": "L3", "b": "L3", "c": "L2"}, False)["overall"] == "L3"
    assert overall_level.overall_level({"a": "L3", "b": "L2"}, False)["overall"] == "L2"
    assert overall_level.overall_level({"a": "L3"}, True)["overall"] == "L0"


# ---------------------------------------------------------------- variant l4_as_l3, and the check asked clause by clause

def test_l4_as_l3_keeps_the_l4_ways_in_the_walk_and_counts_a_shown_one_as_l3():
    assert DEFAULT_TRAVERSAL["l4_as_l3"] is False
    sg = graph_of("LP17")
    llm = ScriptedLLM(walk_script)
    d = traverse.traverse(sg, LP["LP17"], {**ON, "l4_as_l3": True}, llm, [])
    assert d["settings"]["l4_after_l3"] is True and d["settings"]["l4_as_l3"] is True
    assert any(c.get("level") == "L4" for c in d["evidence"])                      # the L4 ways are labelled as before
    assert d["levels"] and all(v["level"] <= "L3" for v in d["levels"].values())   # but no concept is above L3
    off = traverse.traverse(sg, LP["LP17"], {**CFG, "l4_as_l3": True}, ScriptedLLM(walk_script), [])
    assert "l4_as_l3" not in off["settings"] and any(v["level"] == "L4" for v in off["levels"].values())   # it needs l4_after_l3


def test_clause_mode_asks_only_candidate_clauses_and_one_beyond_gives_l4():
    sc = LP["LP19"]
    diag = {"clauses": split_clauses(sc["answer"]), "evidence": []}
    k = clause_no("LP19", "I would add braces")
    script = lambda p: "Answer: beyond\nNew: braces for a longer body" if f"Clause to judge: c{k}:" in p else "Answer: task\nNew: none"   # noqa: E731
    llm = ScriptedLLM(script)
    rec = l4_check.check(sc, graph_of("LP19"), diag, {"for_loop": "L3"}, "L3", "largest share", {**ON, "l4_check_mode": "clause"}, llm, READER)
    asked = [int(re.search(r"Clause to judge: c(\d+):", p).group(1)) for _, p in llm.prompts]
    assert asked == [r["clause"] for r in rec["clauses"]] and k in asked and len(asked) < len(diag["clauses"])
    assert rec["final"] == "L4" and rec["by"] == "L4 check" and l4_check.summary(rec) == f"L4 by clause c{k}: braces for a longer body"
    llm = ScriptedLLM(lambda p: "Answer: task\nNew: none")
    rec = l4_check.check(sc, graph_of("LP19"), diag, {"for_loop": "L3"}, "L3", "largest share", {**ON, "l4_check_mode": "clause"}, llm, READER)
    assert rec["final"] == "L3" and l4_check.summary(rec) == "no L4"
    rec = l4_check.check(LP["LP16"], graph_of("LP16"), {"clauses": split_clauses(LP["LP16"]["answer"]), "evidence": []}, {"for_loop": "L3"}, "L3",
                         "largest share", {**ON, "l4_check_mode": "clause"}, llm, READER)
    assert rec["clauses"] == [] and rec["final"] == "L3"     # nothing new in LP16: no clause is asked about
