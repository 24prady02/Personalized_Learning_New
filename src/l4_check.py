"""The L4 check: made once per answer, after the overall level, and only when that level is L3 (setting ``l4_after_l3``).

Order of the three steps:

1. traverse.py        every concept is labelled L0-L3 (with the setting on, no L4 way is offered in the walk);
2. overall_level.py   the overall level by its rule (held mistake -> L0; else the largest share, a tie to the lower level);
3. this file          only when that level is L3: does the answer show an L4 way that goes beyond the question and the
                      code? At least one such way -> the overall level is L4.

L4 (SOLO extended abstract) is a response that "goes beyond the immediate problem to be solved" (Lister et al. 2006),
"beyond the task requirements" (Vrachnos & Jimoyiannis 2017). Doing what the question asks, even a change, an error or
a new problem that the question itself gives, is relational (L3). SOLO is cumulative, so the answer must first be L3.

The model only labels: one question per answer (prompts.LABEL_L4) puts every L4 way of every component to the model,
which answers beyond / within / not shown for each. The rules here decide. A "beyond" label counts only if

1. its confidence is above ``level_min_conf``;
2. its clauses are not all clauses a held misconception (or a shadow) rests on;
3. ``new_kinds`` finds something new in its clauses: a code token or construct, a concept, an input condition or a
   generalization that the code and the question do not contain. If it finds nothing, the label is treated as within.

Numbers and outputs that come from tracing the given code are never new.
"""
from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Any

import prompts
from model import tag_code

STEP = "l4_check"   # the name of this place in LLM.asks_by_step

# ------------------------------------------------------------------ the scope of the question (no model)


@dataclass(frozen=True)
class Scope:
    """What the code and the question contain: concept ids and code elements, both sorted."""
    concepts: tuple[str, ...]
    elements: tuple[str, ...]

    def as_dict(self) -> dict[str, list[str]]:
        return {"concepts": list(self.concepts), "elements": list(self.elements)}


_CODE_TOKEN = re.compile(r"[A-Za-z_]\w*|\d+(?:\.\d+)?|\+\+|--|[+\-*/%]=|==|!=|<=|>=|&&|\|\||[^\sA-Za-z0-9_]")
# operators a sentence can carry as code. A lone "-", "/" or "!" is left out: in a sentence they are a hyphen, a line
# break in a written output and punctuation.
_PROSE_OPERATOR = re.compile(r"\+\+|--|[+\-*/%]=|==|!=|<=|>=|&&|\|\||[{}\[\]%<>=+*]")
_DOTTED = re.compile(r"[A-Za-z_]\w*(?:\.[A-Za-z_]\w*)+")
_CALL = re.compile(r"\b([A-Za-z_]\w*)\(")
_CAMEL = re.compile(r"\b(?:[a-z]+[A-Z]\w*|[A-Za-z]+_\w+)\b")
_LETTER = re.compile(r"(?<![\w.])[b-z](?!\w|\.\w)")        # a one-letter name; "a" is the English article
# Java words that are not everyday English words
_CODE_WORDS = ("boolean", "char", "instanceof", "int", "null", "printf", "println", "void")
_CODE_WORD = re.compile(r"\b(?:" + "|".join(_CODE_WORDS) + r")\b")
# a construct named by its word: word pattern -> (how it is shown, its code tokens). Data, not code: add a row here.
CONSTRUCT_WORDS: tuple[tuple[str, str, tuple[str, ...]], ...] = (
    (r"(?:curly\s+)?(?:braces|brackets)", "{ }", ("{", "}")),
    (r"square\s+brackets", "[ ]", ("[", "]")),
)
# "without braces", "no braces", "missing braces": the construct is named as absent from the given code. That
# describes the code; it adds nothing to it.
_ABSENT = r"(?:without|no|missing|lacks?|lacking|omits?|omitted|omitting)\s+(?:the\s+|any\s+)?"


def code_elements(code: str) -> set[str]:
    """Every identifier, keyword and operator of a piece of code. Plain numbers are left out: a value such as 2 or 4
    is derived from the code by tracing it and must never count as something new."""
    return {t for t in _CODE_TOKEN.findall(code) if not t[0].isdigit()}


def prose_elements(text: str) -> set[str]:
    """The code elements a sentence carries: operators, dotted names (System.out), called names (println(i)),
    camelCase or under_score names, one-letter variable names and Java-only words. Ordinary words and plain numbers
    are not code elements."""
    found = set(_PROSE_OPERATOR.findall(text)) | set(_CALL.findall(text)) | set(_CAMEL.findall(text))
    found |= set(_LETTER.findall(text)) | set(_CODE_WORD.findall(text))
    for dotted in _DOTTED.findall(text):
        found.update(dotted.split("."))
    return found


def _code_like(hit: dict[str, Any]) -> bool:
    """A recognition pattern that fired on a sentence counts only when it matched code, not English: the matched text
    carries an operator, a call or a Java-only word ("i += 2", "int i", "{"), or the pattern is a command pattern
    (javac). A hyphen, a colon or a lone letter is not enough, so "case-sensitive:" names no switch statement."""
    m = hit.get("match") or ""
    return hit.get("channel") == "command" or bool(_PROSE_OPERATOR.search(m) or _CALL.search(m) or _CODE_WORD.search(m))


def concepts_named(text: str, reader: dict[str, dict[str, Any]], one_word_names: bool = False) -> dict[str, str]:
    """Concepts a sentence names by a code token or by their exact name: concept id -> the text that names it. A code
    token is a recognition pattern of the graph (``model.tag_code``) that matched code. The exact name is the concept
    id with its underscores read as spaces ("infinite loop" for infinite_loop); only a name of two or more words is
    read this way in a clause, because a one-word name ("print", "run", "block") is also an everyday word. Loose
    aliases ("system", "print" in plain English) are not read. ``one_word_names`` reads the one-word names too: used
    for the question, where a wider scope only makes it harder for a clause to count as new."""
    named: dict[str, str] = {}
    for cid, hits in tag_code(text, reader).items():
        hit = next((h for h in hits if _code_like(h)), None)
        if hit is not None:
            named[cid] = (hit.get("match") or "").strip()
    low = " ".join(text.lower().split())
    for cid in sorted(reader):
        if ("_" in cid or one_word_names) and cid not in named and re.search(r"(?<![a-z0-9_])" + re.escape(cid.replace("_", " ")) + r"(?![a-z0-9_])", low):
            named[cid] = cid.replace("_", " ")
    return dict(sorted(named.items()))


def question_scope(code: str, question: str, reader: dict[str, dict[str, Any]]) -> Scope:
    """The scope of the question: the concepts the recognition patterns tag in the code and in the question, plus the
    concepts the question names by their exact name; and the code tokens and constructs of the code and the question."""
    concepts = set(tag_code(code, reader)) | set(tag_code(question, reader)) | set(concepts_named(question, reader, one_word_names=True))
    elements = code_elements(code) | prose_elements(question)
    low = (code + "\n" + question).lower()
    for pat, _, tokens in CONSTRUCT_WORDS:          # the question may name a construct by its word ("add braces")
        if re.search(r"\b" + pat + r"\b", low):
            elements |= set(tokens)
    return Scope(tuple(sorted(concepts)), tuple(sorted(elements)))


# ------------------------------------------------------------------ what is new in a clause (no model)

_COMPARE = r"(?:<=|>=|==|!=|<|>|=)"
# "if n <= 1", "for n = 6", "when x > 10"
_CONDITION = re.compile(r"\b(?:if|when|whenever|unless|for|while|once)\s+(?:the\s+|any\s+)?([A-Za-z_]\w*)\s*(" + _COMPARE + r")\s*(-?\w+)", re.I)
# "for any n greater than 5", "if n is less than 1"
_CONDITION_WORDS = re.compile(r"\b(?:if|when|whenever|unless|for)\s+(?:the\s+|any\s+|an?\s+)?[A-Za-z_]\w*\s+(?:(?:is|are)\s+)?"
                              r"(?:greater|less|larger|smaller|bigger|more|fewer)\s+than\b", re.I)
_INPUT_CLASSES = "negative|positive|empty|null|zero|even|odd|sorted|unsorted|huge|large|larger"
# "for negative n", "when the array is empty", "with an empty string"
_INPUT_CLASS = re.compile(r"\b(?:for|when|if|with|on)\s+(?:an?\s+|the\s+|any\s+|all\s+)?(" + _INPUT_CLASSES + r")\b"
                          r"|\b(?:is|are|were|being)\s+(empty|null|negative|zero|sorted|unsorted)\b", re.I)
_GENERAL = (r"\bwhenever\b", r"\bany\s+(?:\w+\s+)?(?:loop|program|statement|code|method|variable)s?\s+(?:that|which|with|where)\b",
            r"\bin general\b", r"\bevery time\s+an?\b.*\b(?:is|are)\b")


def _squeeze(text: str) -> str:
    return re.sub(r"\s+", "", text.lower())


def new_conditions(clause: str, code: str, question: str) -> list[str]:
    """Input conditions the clause states and neither the code nor the question states. A comparison is "stated" when
    the same comparison stands in the code or the question (spaces ignored); a class of inputs (negative, empty, ...)
    when the code or the question uses the word."""
    given = _squeeze(code) + "\n" + _squeeze(question)
    words = (code + "\n" + question).lower()
    out: list[str] = []
    for name, op, value in _CONDITION.findall(clause):
        cond = f"{name} {op} {value}"
        if _squeeze(cond) not in given and cond not in out:
            out.append(cond)
    for m in _CONDITION_WORDS.finditer(clause):
        cond = " ".join(m.group(0).split())
        if _squeeze(cond) not in given and cond not in out:
            out.append(cond)
    for a, b in _INPUT_CLASS.findall(clause):
        cls = (a or b).lower()
        if not re.search(r"\b" + cls + r"\b", words) and cls not in out:
            out.append(cls)
    return out


def new_kinds(clause: str, scope: Scope, code: str, question: str, reader: dict[str, dict[str, Any]]) -> list[str]:
    """What one clause contains that the code and the question do not. The one definition of "new", used everywhere:

      1. a code token or construct that is not in the scope ("+=", or "braces" when no { } is in the code or the question);
      2. a concept named by its exact name or by a code token, not in the scope;
      3. an input condition the code and the question do not state ("for negative n", "if n <= 1");
      4. a generalization over code ("whenever", "any loop that", "in general", "every time a ... is").

    Each item of the list names the kind and the thing ("code construct { }", "generalization whenever"). Empty when
    the clause stays inside the scope. A number or an output is never new: it comes from tracing the code."""
    out: list[str] = []
    have = set(scope.elements)
    out += [f"code token {t}" for t in sorted(prose_elements(clause) - have)]
    for pat, shown, tokens in CONSTRUCT_WORDS:
        if have & set(tokens) or any(t in prose_elements(clause) for t in tokens):
            continue                                 # in the scope, or already counted above as a token
        named = [m for m in re.finditer(r"\b" + pat + r"\b", clause, re.I)]
        if any(not re.search(_ABSENT + r"$", clause[:m.start()], re.I) for m in named):
            out.append(f"code construct {shown}")
    out += [f"concept {c}" for c in concepts_named(clause, reader) if c not in scope.concepts]
    out += [f"input condition {c}" for c in new_conditions(clause, code, question)]
    out += [f"generalization {m.group(0)}" for m in (re.search(p, clause, re.I) for p in _GENERAL) if m]
    return out


# ------------------------------------------------------------------ the L4 ways of the components

def l4_ways(sg: dict[str, Any], comps: list[str]) -> list[dict[str, Any]]:
    """Every L4 way of every component, from the has_level edges of the subgraph whose level is L4, in id order. No
    pruning. Ways of kind "misconception" are left out, as in the walk. Each way gets a short number (w1, w2, ...) for
    the reply."""
    out: list[dict[str, Any]] = []
    for le in sorted(sg["level_edges"], key=lambda x: (x["source"], x["target"])):
        if le["level"] != "L4" or le["source"] not in comps:
            continue
        for i, w in enumerate(le.get("ways") or []):
            if (w.get("way") or "") == "misconception":
                continue
            out.append({"no": f"w{len(out) + 1}", "edge": f"lvl:{le['target']}#{i}", "concept": le["source"],
                        "way": (w.get("way") or "").replace("_", " "), "rule": w.get("exact_rule") or w.get("edge_logic") or ""})
    return out


_LABELS = ("beyond", "within", "not shown")


def parse_l4(reply: str, valid: list[str], n_clauses: int) -> dict[str, dict[str, Any]]:
    """One line per way: ``w3 | beyond | clauses: 6 | confidence: 0.8 | new: adds braces`` -> way number -> label,
    clauses (1-based), confidence and the new thing. A way the reply leaves out, or an unknown label, is not shown."""
    out: dict[str, dict[str, Any]] = {}
    for line in reply.splitlines():
        parts = [p.strip() for p in line.strip().strip("{}").split("|")]
        if len(parts) < 2 or parts[0] not in valid or parts[0] in out:
            continue
        low = parts[1].lower()
        label = next((a for a in _LABELS if low.startswith(a)), "not shown")
        rest = " | ".join(parts[2:])
        m = re.search(r"clauses?:\s*([^|]*)", rest, re.I)
        ids = sorted({int(t) for t in re.findall(r"\d+", m.group(1)) if 1 <= int(t) <= n_clauses}) if m else []
        m = re.search(r"confidence:\s*([0-9]*\.?[0-9]+)", rest, re.I)
        conf = max(0.0, min(1.0, float(m.group(1)))) if m else 0.0
        m = re.search(r"new:\s*(.*)$", rest, re.I)
        new = (m.group(1) if m else "").strip().strip(".")
        if new.lower() in ("none", "nothing", "n/a", "-"):
            new = ""
        out[parts[0]] = {"label": label, "clauses": ids if label != "not shown" else [], "confidence": conf,
                         "new_thing": new if label == "beyond" else ""}
    for no in valid:
        out.setdefault(no, {"label": "not shown", "clauses": [], "confidence": 0.0, "new_thing": ""})
    return out


def mistake_clauses(diag: dict[str, Any]) -> set[int]:
    """Clause numbers (1-based) a held misconception rests on, shadows included: every misconception edge of the
    evidence labelled held."""
    return {k for c in diag.get("evidence", []) if c.get("kind") == "misconception" and c.get("label") == "held" for k in c.get("clauses") or []}


# ------------------------------------------------------------------ the check

def check(sc: dict[str, Any], sg: dict[str, Any], diag: dict[str, Any], comps: dict[str, str], base: str | None, by: str,
          cfg: dict[str, Any], llm: Any, reader: dict[str, dict[str, Any]]) -> dict[str, Any]:
    """The L4 check of one answer. ``comps`` and ``base`` are the components and the overall level of overall_level.py
    (unchanged); ``by`` is what decided that level. The model is asked once, and only when ``base`` is L3. Returns the
    record written to <sid>_l4check.json; its "final" is L4 when at least one beyond label counts, otherwise ``base``."""
    out: dict[str, Any] = {"scenario": sc["id"], "base": base, "run": False}
    if base != "L3":
        out.update(why="the overall level is not L3", final=base, by=by)
        return out
    code, question = sc["code"], sc.get("question", "")
    clauses = diag["clauses"]
    scope = question_scope(code, question, reader)
    if cfg.get("l4_check_mode") == "clause":
        return _check_clauses(out, sc, diag, scope, base, by, llm, reader)
    ways = l4_ways(sg, sorted(comps))
    out.update(run=True, scope=scope.as_dict(), ways=[])
    if not ways:
        out.update(why="no component has an L4 way in the graph", final=base, by=by)
        return out
    prompt = prompts.LABEL_L4.format(
        code=code, question=question, clauses="\n".join(f"c{i + 1}: {c}" for i, c in enumerate(clauses)),
        ways="\n".join(f"- {w['no']} | concept {w['concept']} | way {w['way']} | rule: {w['rule']}" for w in ways), **prompts.few_shot_fields())
    labels = parse_l4(llm.ask(prompt, STEP), [w["no"] for w in ways], len(clauses))
    min_conf = float(cfg.get("level_min_conf", 0.60))
    mis = mistake_clauses(diag)
    for w in ways:
        lab = labels[w["no"]]
        row = {"concept": w["concept"], "way": w["way"], "edge": w["edge"], **lab, "new_kinds": [], "counts": False}
        if lab["label"] == "beyond":
            for k in lab["clauses"]:
                for kind in new_kinds(clauses[k - 1], scope, code, question, reader):
                    if kind not in row["new_kinds"]:
                        row["new_kinds"].append(kind)
            if lab["confidence"] <= min_conf:
                row["why"] = f"beyond, but confidence {lab['confidence']:.2f} is not above {min_conf:.2f}"
            elif not lab["clauses"]:
                row["why"] = "beyond, but no clause is given"
            elif set(lab["clauses"]) <= mis:
                row["why"] = "beyond, but all its clauses are clauses a held misconception rests on"
            elif not row["new_kinds"]:
                row["why"] = "beyond, but its clauses hold nothing that is new to the code and the question: treated as within"
            else:
                row.update(counts=True, why="beyond, new: " + "; ".join(row["new_kinds"]))
        else:
            row["why"] = lab["label"]
        out["ways"].append(row)
    counting = [r for r in out["ways"] if r["counts"]]
    if counting:
        out.update(final="L4", by="L4 check")
    else:
        out.update(final=base, by=by)
    return out


def _check_clauses(out: dict[str, Any], sc: dict[str, Any], diag: dict[str, Any], scope: Scope, base: str, by: str, llm: Any,
                   reader: dict[str, dict[str, Any]]) -> dict[str, Any]:
    """The check asked clause by clause (mode "clause"). Rules pick the candidates: a clause in which ``new_kinds``
    finds something new and that is not a clause a held misconception rests on. Each candidate is put to the model
    once (prompts.TASK_OR_BEYOND: is this clause the task, or does it go beyond the question and the program?). One
    clause confirmed as beyond -> L4."""
    code, question, clauses = sc["code"], sc.get("question", ""), diag["clauses"]
    text = "\n".join(f"c{i + 1}: {c}" for i, c in enumerate(clauses))
    mis = mistake_clauses(diag)
    out.update(run=True, scope=scope.as_dict(), mode="clause", clauses=[])
    for i, cl in enumerate(clauses):
        kinds = new_kinds(cl, scope, code, question, reader)
        if not kinds:
            continue
        row: dict[str, Any] = {"clause": i + 1, "text": cl, "new_kinds": kinds, "label": None, "new_thing": "", "counts": False}
        if i + 1 in mis:
            row["why"] = "a held misconception rests on this clause: not asked"
        else:
            reply = llm.ask(prompts.TASK_OR_BEYOND.format(code=code, question=question, clauses=text, k=i + 1, clause=cl, **prompts.few_shot_fields()), STEP)
            m = re.search(r"Answer:\s*([A-Za-z]+)", reply)
            answer = (m.group(1) if m else reply.strip().split("\n")[0]).strip().lower()
            m = re.search(r"New:\s*(.+)", reply)
            new = (m.group(1) if m else "").strip().strip(".")
            new = "" if new.lower() in ("none", "nothing", "n/a", "-") else new
            beyond = answer.startswith("beyond") and bool(new)
            row.update(label="beyond" if beyond else "task", new_thing=new if beyond else "", counts=beyond,
                       why=("beyond, new: " + "; ".join(kinds)) if beyond else "the model reads this clause as the task")
        out["clauses"].append(row)
    if any(r["counts"] for r in out["clauses"]):
        out.update(final="L4", by="L4 check")
    else:
        out.update(final=base, by=by)
    return out


def summary(rec: dict[str, Any]) -> str:
    """One cell for the results table: ``not run`` / ``no L4`` / ``L4 by <concept> <way> c<k>: <new thing>``."""
    if not rec.get("run"):
        return "not run"
    if rec.get("mode") == "clause":
        hit = [r for r in rec.get("clauses", []) if r["counts"]]
        return ("L4 by " + "; ".join(f"clause c{r['clause']}: {r['new_thing']}" for r in hit)) if hit else "no L4"
    counting = [r for r in rec.get("ways", []) if r["counts"]]
    if not counting:
        return "no L4"
    return "L4 by " + "; ".join(f"{r['concept']} {r['way']} {', '.join(f'c{k}' for k in r['clauses'])}: {r['new_thing'] or r['new_kinds'][0]}" for r in counting)
