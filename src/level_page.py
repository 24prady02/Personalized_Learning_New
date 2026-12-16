"""The page of one LP run: how the overall level of the answer was arrived at, step by step, with the numbers of the run.

    page(sid, sc, sg, diag, rec, figure) -> the Markdown text of LP_level_classified/runs/<sid>/README.md

``rec`` is the record of the L4 check (data/processed/<sid>_l4check.json, written by demo.run or overall_level.py):
the base level by the share rule, the check and the final level. Steps 1 to 5 are the rule of overall_level.py; step 6
is the L4 check of l4_check.py. Nothing is computed here that those two files do not compute; this file only words it.
"""
from __future__ import annotations

import re
from collections import Counter
from typing import Any

from level_page_text import TEXT
from overall_level import overall_level

NL = chr(10)
NAMES = {"L0": "prestructural", "L1": "unistructural", "L2": "multistructural", "L3": "relational", "L4": "extended abstract"}
LEVELS_TABLE = """| Level | Name | What an answer at this level does |
|---|---|---|
| L0 | prestructural | holds a rule that contradicts Java, or reads the code in an everyday sense |
| L1 | unistructural | names a part or states one rule without applying it |
| L2 | multistructural | applies the rules to the code step by step (a trace, a predicted output, one step) |
| L3 | relational | relates the parts to each other or gives the purpose of the whole; also predicts the change, diagnoses the error or writes the program that the question asks for |
| L4 | extended abstract | goes beyond the question and the code: a general rule, a case or a change that nobody asked about |"""


def _way(w: str | None) -> str:
    return (w or "").replace("_", " ")


def _lv(level: str | None) -> str:
    return level or "no level"


def _shown(diag: dict, concept: str) -> list[dict]:
    """The ways shown on a concept that count, as the level rule sees them (a shown L4 way counts at L3)."""
    skip = {x["edge"] for x in (diag.get("level_v2") or {}).get("not_counted", [])}
    as_l3 = bool((diag.get("settings") or {}).get("l4_as_l3"))
    out = []
    for c in diag.get("evidence", []):
        if c.get("kind") == "level" and c.get("label") == "shown" and c["source"] == concept and c["edge"] not in skip:
            from_l4 = as_l3 and c["level"] == "L4"
            out.append({"level": "L3" if from_l4 else c["level"], "way": _way(c.get("way")), "confidence": c["confidence"], "from_l4": from_l4})
    return sorted(out, key=lambda w: (w["level"], -w["confidence"], w["way"]))


def _ways_text(ways: list[dict]) -> str:
    return "; ".join(f'{w["level"]} "{w["way"]}" (confidence {w["confidence"]:.2f}' + (", filed at L4 in the graph" if w["from_l4"] else "") + ")" for w in ways)


def page(sid: str, sc: dict[str, Any], sg: dict[str, Any], diag: dict[str, Any], rec: dict[str, Any], figure: str | None) -> str:
    exp = sc.get("expected") or {}
    levels, comp = diag.get("levels", {}), rec.get("components") or {}
    root = diag.get("root_cause") or {}
    held = diag.get("held_misconceptions", [])
    mis = {m["id"]: m for m in sg["misconceptions"]}
    base, final = rec.get("base"), rec.get("final")
    want = overall_level(exp.get("levels", {}), bool(exp.get("held")))["overall"]
    generic = {c["id"] for c in sg["concepts"] if c.get("generic")}
    count = Counter(comp.values())
    n = len(comp)
    out: list[str] = []
    w = out.append

    w(f"# {sid}: the overall level and how it was arrived at" + NL)
    w(TEXT["intro"].replace("LP16", sid) + NL)
    w("## The answer that was read" + NL)
    w("```java" + NL + sc["code"] + NL + "```" + NL)
    w(f"**Question.** {sc.get('question', '')}" + NL)
    w(f"**Student's answer.** {sc.get('answer', '')}" + NL)
    if exp.get("way"):
        w(f"**What this scenario was written to test.** {_lv(want)}: {exp['way']}." + NL)

    # ---- result
    w("## Result" + NL)
    if final == "L4":
        decided = "no mistake is held and most components are at L3; one sentence then goes beyond the question and the code (step 6 below)"
    elif root.get("concept"):
        decided = "a real mistake is held, so the answer is L0 (step 3 below)"
    elif not comp:
        decided = "no component has a level, so there is nothing to count (step 1 below)"
    else:
        decided = "no mistake is held, so the level that most components have (step 4 below)" + (
            "; the L4 check found nothing beyond the question (step 6 below)" if rec.get("run") else "")
    w(f"- **Overall level: {_lv(final)}**" + (f" ({NAMES[final]})" if final else ""))
    w(f"- **Decided by:** {decided}")
    w(f"- **Expected by design:** {_lv(want)}. **Match: {'yes' if final == want else 'NO'}**" + NL)

    w("## The five levels" + NL)
    w(LEVELS_TABLE + NL)
    w(TEXT["levels_after"] + NL)

    # ---- step 1
    w("## Step 1. Which concepts were taken" + NL)
    w(re.sub(r"found \d+ concepts", f"found {len(sg['concepts'])} concepts", TEXT["step1_intro"]) + NL)
    w("| Concept | Generic | Level | Taken as a component? |" + NL + "|---|---|---|---|")
    for c in sorted(x["id"] for x in sg["concepts"]):
        lv = (levels.get(c) or {}).get("level")
        if c in comp:
            why = "**yes**" + (": a real mistake is held on it" if c in generic else "")
        elif c in generic:
            why = "no: generic" + (", and the answer shows nothing about it" if not lv else "")
        else:
            why = "no: the answer shows nothing about it, so it has no level"
        w(f"| `{c}` | {'yes' if c in generic else ''} | {lv or 'none'} | {why} |")
    w("")
    w(f"**Components of this answer: {n}.**" + (" " + ", ".join(f"`{c}`" for c in comp) + "." if comp else "") + NL)
    if figure:
        w(f"![The concepts of this run, coloured by level]({figure})" + NL)
        w(TEXT["caption"].replace("green L4)", "green L4; with the L4 check no single concept is above L3)") + NL)
    w(TEXT["where1"] + NL)

    # ---- step 2
    w("## Step 2. The level of each component" + NL)
    w(TEXT["step2_intro"] + NL)
    if (diag.get("settings") or {}).get("l4_as_l3"):
        w("Three ways are filed at L4 in the graph: \"predict a change\", \"diagnose an error\" and \"transfer to a new program\". "
          "When one of them is shown it counts here as a way at **L3**: an answer that predicts the change, finds the error or writes the "
          "program that the question asks for has met the task, and that is relational. So no component is above L3. "
          "Whether the answer as a whole is L4 is decided in step 6." + NL)
    lv2 = diag.get("level_v2") or {}
    for c, lvl in comp.items():
        v = levels.get(c) or {}
        ways = _shown(diag, c)
        w(f"### `{c}`: {lvl}" + NL)
        if v.get("way") == "misconception":
            m = mis.get(v.get("misconception"), {})
            w(f"- **Rule (a).** The student holds the wrong rule **{v.get('misconception')}** on this concept.")
            w(f"- Wrong rule: \"{m.get('wrong_belief', '')}\"")
            w(f"- Right rule: \"{m.get('correct_rule', '')}\"")
            w(f"- Student's words: \"{v.get('quote', '')}\"")
            if ways:
                w(f"- Ways also shown on this concept (they do not change the L0): {_ways_text(ways)}.")
        elif v.get("way") == "error":
            m = mis.get(v.get("error"), {})
            w(f"- **Rule (a).** The student breaks the rule **{v.get('error')}** on this concept, and this concept is the root cause.")
            w(f"- Broken rule: \"{m.get('wrong_belief', '')}\"")
            w(f"- Right rule: \"{m.get('correct_rule', '')}\"")
            w(f"- Student's words: \"{v.get('quote', '')}\"")
            if ways:
                w(f"- Ways also shown on this concept (they do not change the L0): {_ways_text(ways)}.")
        elif not v:
            w("- **Rule (a).** A real mistake is held on this concept and no way is shown on it, so it counts as L0.")
        elif lvl == "L0":
            w(f"- **Rule (b).** Only L0 ways are shown: {_way(v.get('way'))}.")
            w(f"- Student's words: \"{v.get('quote', '')}\"")
            w(f"- All ways shown on this concept: {_ways_text(ways)}.")
        else:
            from_l4 = "@L4#" in (v.get("edge") or "")
            w(f"- **Rule (c).** The highest way shown is **{lvl} \"{_way(v.get('way'))}\"**"
              + (" (filed at L4 in the graph; it counts as L3, see above)." if from_l4 else "."))
            w(f"- Student's words: \"{v.get('quote', '')}\"")
            w(f"- All ways shown on this concept: {_ways_text(ways)}.")
        errs = sorted({h["misconception"] for h in held if h["kind"] == "error" and h["concept"] == c and v.get("way") != "error"}
                      | {e["error"] for e in diag.get("error_evidence", []) if e["concept"] == c})
        for e in errs:
            if v.get("way") != "misconception":
                w(f"- The error {e} is also noted on this concept. An error makes a concept L0 only at the root cause, so the level here stays {lvl}.")
        nc = [x for x in lv2.get("not_counted", []) if x["concept"] == c]
        if nc:
            w("- Shown, but not counted: " + "; ".join(f'{x["level"]} "{_way(x.get("way"))}" ({x["reason"]})' for x in nc) + ".")
        wr = [x for x in lv2.get("wrong_ways", []) if x["concept"] == c]
        if wr:
            w("- The student does this kind of thing, but what is said is wrong in Java, so it is not counted: "
              + "; ".join(f'{x["level"]} "{_way(x.get("way"))}"' for x in wr) + ".")
        w("")
    if not comp:
        w("No concept is a component in this run: no way of any level is shown on a non-generic concept, and no mistake is held." + NL)
    w(TEXT["where2"] + NL)

    # ---- step 3
    w("## Step 3. Is a real mistake held?" + NL)
    w(TEXT["step3_intro"] + NL)
    if held:
        w("| Mistake | Kind | At concept | Student's words |" + NL + "|---|---|---|---|")
        for h in sorted(held, key=lambda h: (h["misconception"], h["concept"])):
            w(f"| {h['misconception']} | {h['kind']} | `{h['concept']}` | {h['quote']} |")
        w("")
        for name in sorted({h["misconception"] for h in held}):
            m = mis.get(name, {})
            w(f"- **{name}.** Wrong rule: \"{m.get('wrong_belief', '')}\" Right rule: \"{m.get('correct_rule', '')}\"")
        w("")
    if root.get("concept"):
        w(f"**Yes.** Root cause: `{root['concept']}`" + (f", with {root['misconception']}." if root.get("misconception") else ".") + NL)
        w("**Rule: an answer that is built on a wrong rule is L0, however well its other parts are done.** So the overall level is **L0**, "
          "and the count in step 4 is given for information only." + NL)
    else:
        w("**No.** No wrong rule or broken rule is held in this answer, so the overall level is decided by the count in step 4"
          + (" and the check in step 6." if rec.get("run") else ".") + NL)
    w(TEXT["where3"] + NL)

    # ---- step 4
    w("## Step 4. Count the components at each level" + NL)
    share_level = None
    if comp:
        w("| Level | Components at this level | Number | Share |" + NL + "|---|---|---|---|")
        for lv in sorted(count):
            w(f"| {lv} | " + ", ".join(f"`{c}`" for c, x in comp.items() if x == lv) + f" | {count[lv]} | {count[lv]} ÷ {n} = {count[lv] / n:.2f} |")
        w("")
        best = max(count.values())
        top = sorted(lv for lv, k in count.items() if k == best)
        share_level = top[0]
        if len(top) > 1:
            w(f"{' and '.join(top)} have the same number of components ({best} each). On a tie the lower level is taken, the one the answer "
              f"reliably reaches: **{share_level}**." + NL)
        else:
            w(f"The largest share is at **{share_level}** ({best} of {n} components)." + NL)
        if root.get("concept"):
            w("Because a real mistake is held (step 3), this count does not decide: the overall level stays **L0**." + NL)
        else:
            w(f"No mistake is held, so this decides: the level by count is **{share_level}**."
              + (" Because it is L3, the answer goes on to the L4 check (step 6)." if share_level == "L3" else "") + NL)
    else:
        w("There is no component, so there is nothing to count. **The answer gets no level.**" + NL)
    w(TEXT["where4"] + NL)

    # ---- step 5
    w("## Step 5. How far apart are the components?" + NL)
    if comp:
        nums = sorted(int(x[1]) for x in comp.values())
        w(f"The lowest component level is L{nums[0]} and the highest is L{nums[-1]}: {nums[-1]} − {nums[0]} = {nums[-1] - nums[0]}." + NL)
        if nums[-1] - nums[0] <= 1:
            w("The components are at most one level apart, so the answer is **coherent**: the one overall level describes it well." + NL)
        else:
            w("The components are two or more levels apart, so the answer is marked **LOW coherence**: the one overall level hides real "
              "differences between the parts, and the table of step 2 should be read with it." + NL)
    else:
        w("Not applicable: there is no component." + NL)
    w(TEXT["where5"] + NL)

    # ---- step 6
    w("## Step 6. The L4 check: does the answer go beyond the question?" + NL)
    w("L4 is not a level of one concept. It is decided once for the whole answer, and only when the level so far is L3: "
      "the levels build on each other, so an answer must first relate the parts before it can go beyond them. "
      "The answer is L4 when at least one correct sentence adds something that is in neither the question nor the code. "
      "Doing what the question asks is L3, even when the question itself gives a change, an error or a new problem." + NL)
    if not rec.get("run"):
        if root.get("concept"):
            w("**Not made.** A real mistake is held, so the level is L0 and the check is not made." + NL)
        elif not comp:
            w("**Not made.** The answer has no level." + NL)
        else:
            w(f"**Not made.** The level so far is {_lv(base)}, not L3, so the check is not made. The overall level stays **{_lv(base)}**." + NL)
    else:
        rows = rec.get("clauses")
        if rows is None:
            w("The level so far is L3, so the check is made. Two parts:" + NL)
            w("1. **The model is asked once about the L4 ways of the graph.** Every way that the graph files at L4 on a component of this answer "
              "(predict a change, diagnose an error, transfer to a new program, each with its exact rule) is put to the model together with the code, "
              "the question and the numbered clauses. For each way it answers *beyond* (the answer does it and adds something the question and the "
              "code do not contain), *within* (the answer does it with what the question or the code gives) or *not shown*.")
            w("2. **Rules decide.** A *beyond* counts only when its confidence is above 0.60, its clauses are not all clauses of a held mistake, and "
              "the rules find something new in those clauses: a code token or construct, a concept named by its exact name or a code token, an input "
              "condition, or a general rule (\"whenever\", \"any loop that\") that is in neither the code nor the question. A number or an output "
              "that comes from tracing the code is never new. One counting way is enough." + NL)
            w(f"The graph has {len(rec.get('ways', []))} L4 ways on the {len(comp)} components of this answer. The table lists those the model did not answer \"not shown\"." + NL)
        else:
            w("The level so far is L3, so the check is made. Two parts:" + NL)
        if rows is not None:
            w("1. **Rules pick the sentences that hold something new.** A clause is a candidate when it contains a code token or construct, a "
          "concept named by its exact name or a code token, an input condition, or a general rule (\"whenever\", \"any loop that\") that is "
          "in neither the code nor the question. A number or an output that comes from tracing the code is never new.")
            w("2. **The model is asked about each candidate, one at a time:** is this clause the task (what the question asks for), or does it "
              "go beyond the question and the program? One clause confirmed as beyond is enough." + NL)
        if rows is None:                                   # the check in its other form: one question over the L4 ways
            hit = [r for r in rec.get("ways", []) if r.get("label") != "not shown"]
            if hit:
                w("| Concept | Way | Model's reply | Clauses | Confidence | New thing (model) | New (rules) | Counts |" + NL + "|---|---|---|---|---|---|---|---|")
                for r in hit:
                    w(f"| `{r['concept']}` | {r['way']} | {r['label']} | {', '.join(f'c{k}' for k in r['clauses'])} | {r['confidence']:.2f} | "
                      f"{r.get('new_thing') or ''} | {'; '.join(r.get('new_kinds', []))} | {'**yes**' if r['counts'] else 'no'} |")
                w("")
            else:
                w("The model answered \"not shown\" for every way." + NL)
        elif rows:
            w("| Clause | Student's words | What is new in it (rules) | Model's reply | Counts for L4 |" + NL + "|---|---|---|---|---|")
            for r in rows:
                reply = "not asked" if r.get("label") is None else (f"beyond: {r['new_thing']}" if r["label"] == "beyond" else "the task")
                w(f"| c{r['clause']} | {r['text']} | {'; '.join(r['new_kinds'])} | {reply} | {'**yes**' if r['counts'] else 'no'} |")
            w("")
        else:
            w("No clause of this answer holds anything that is new to the code and the question, so there was nothing to ask the model." + NL)
        if final == "L4":
            w("**At least one sentence goes beyond the question and the code, so the overall level is L4.**" + NL)
        else:
            w("**Nothing in the answer goes beyond the question and the code, so the overall level stays L3.**" + NL)
    w("**Where this step comes from**" + NL)
    w("- **This step is this project's own.** It applies the definition of the highest SOLO level to the whole answer.")
    w("- Lister et al. 2006: an extended abstract response \"goes beyond the immediate problem to be solved, and links the problem to a broader context\".")
    w("- Vrachnos & Jimoyiannis 2017: L4 is \"going beyond key programming principles or the problem assigned\"; modifying given code is coded as relational (L3).")
    w("- These two quotations are those given in the task description for this step; they were not checked again against the papers here." + NL)

    # ---- conclusion
    w("## Conclusion" + NL)
    got = overall_level(comp, bool(root.get("concept")))
    shares = ", ".join(f"{lv} {s:.2f}" for lv, s in got["shares"].items())
    coh = "coherent" if got["coherent"] else "LOW coherence"
    if not comp:
        w("No component has a level, so this answer gets **no level**." + NL)
    elif root.get("concept"):
        w(f"{n} components; a real mistake is held ({root.get('misconception') or 'an error'} at `{root['concept']}`); so the overall level is **L0**. "
          f"Shares: {shares}; {coh}." + NL)
    elif final == "L4":
        w(f"{n} components; no mistake is held; the largest share is at L3; the L4 check finds a sentence that goes beyond the question; "
          f"so the overall level is **L4**. Shares: {shares}; {coh}." + NL)
    else:
        w(f"{n} components; no mistake is held; the largest share is at {share_level}"
          + ("; the L4 check finds nothing beyond the question" if rec.get("run") else "")
          + f"; so the overall level is **{_lv(final)}**. Shares: {shares}; {coh}." + NL)
    w("| | Overall level | Components | Held mistake | Root cause |" + NL + "|---|---|---|---|---|")
    w(f"| This run | {_lv(final)} | " + (", ".join(f"`{c}` {lv}" for c, lv in comp.items()) or "none") + " | "
      + (", ".join(sorted({h['misconception'] for h in held})) or "none") + f" | {('`' + root['concept'] + '`') if root.get('concept') else 'none'} |")
    w(f"| Expected by design | {_lv(want)} | " + (", ".join(f"`{c}` {lv}" for c, lv in (exp.get('levels') or {}).items()) or "none") + " | "
      + (", ".join(exp.get("held", [])) or "none") + f" | {('`' + exp['root'] + '`') if exp.get('root') else 'none'} |" + NL)
    w("The expected result lists only the main concept the scenario was written for; the run levels every concept the answer touches, so it usually has more components."
      + (" Where L4 is expected it is the level of the whole answer; in the run no single concept is above L3." if want == "L4" else "") + NL)
    stage7 = diag.get("overall_level_stage7", diag.get("overall_level"))
    if stage7 != base:
        w(f"Note: the walk's own Stage 7 rule gives {_lv(stage7)} for this run (it also counts generic concepts and takes the middle level); "
          f"the rule of this folder gives {_lv(base)} before the L4 check." + NL)
    w("## Sources" + NL)
    w(TEXT["sources"] + NL + "- Lister et al. 2006 and Vrachnos & Jimoyiannis 2017: what makes an answer extended abstract (step 6)." + NL)
    return NL.join(out)
