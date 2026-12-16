"""One overall level per scenario from its component levels. The rule and how it was arrived at: LP_level_classified/README.md.

    python src/overall_level.py --scenarios data/raw/scenarios_loop_LP.json [--tag lp] [--out LP_level_classified/results_LP]
    python src/overall_level.py --scenarios data/raw/scenarios_loop_LP.json --tag l4a --l4-after-l3     # with step 5

The rule:
1. Components: the non-generic concepts that have a level, plus any concept where a real mistake is held (a held
   misconception or error that is not a shadow). A held mistake on a concept without a level counts as L0.
2. A real mistake is held (the walk names a root cause) -> the overall level is L0.
3. Otherwise -> the level with the largest share of components; on a tie, the lower level. No component -> no level.
4. Beside the level: the share of components at each level and the coherence flag (coherent when the component
   levels are at most one level apart, otherwise "LOW coherence").

5. Only with the setting --l4-after-l3 (trial, this project's own step): if the level of steps 2 and 3 is L3, the answer
   is checked once more against the question (l4_check.py, one model question). If it shows at least one L4 way that
   goes beyond the question and the code, the overall level is L4. Shares and coherence stay those of the L0-L3
   component levels. The diagnoses must then come from traverse.py --l4-after-l3 (no L4 way in the walk).

Step 2 is this project's own step; steps 1, 3 and 4 follow the LP test instructions (after Jin et al.). The share rule
alone (step 3 for every answer) is also reported, for comparison.

The same rule is applied to the expected result of the scenario file ("expected": {"levels": {...}, "held": [...]}),
so the system and the expected result are compared in the same way. Writes <out>.csv and <out>.md.
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from utils import KG_PATH, PROCESSED_DIR, RESULTS_DIR, ROOT, load_config, load_kg, load_scenarios, reader_blocks  # noqa: E402

NL = chr(10)


def share_rule(levels: dict[str, str]) -> dict:
    """Component levels -> shares, coherence and the level with the largest share (tie: the lower level)."""
    if not levels:
        return {"shares": {}, "coherent": None, "overall": None}
    count = Counter(levels.values())
    shares = {lv: round(n / len(levels), 2) for lv, n in sorted(count.items())}
    nums = [int(lv[1]) for lv in levels.values()]
    best = max(count.values())
    return {"shares": shares, "coherent": max(nums) - min(nums) <= 1, "overall": min(lv for lv, n in count.items() if n == best)}


overall = share_rule      # earlier name


def overall_level(levels: dict[str, str], mistake_held: bool) -> dict:
    """The rule: a held mistake -> L0; otherwise the share rule. Shares and coherence are reported in both cases."""
    r = dict(share_rule(levels))
    r["share_overall"] = r["overall"]
    if mistake_held:
        r["overall"] = "L0"
    r["by"] = "held mistake" if mistake_held else ("largest share" if levels else "no component")
    return r


def components(diag: dict, sg: dict) -> dict[str, str]:
    generic = {c["id"] for c in sg["concepts"] if c.get("generic")}
    comp = {c: v["level"] for c, v in diag.get("levels", {}).items() if v.get("level") and c not in generic}
    for h in diag.get("held_misconceptions", []):            # a real mistake: the concept is a component, generic or not
        comp[h["concept"]] = (diag.get("levels", {}).get(h["concept"]) or {}).get("level") or "L0"
    return dict(sorted(comp.items()))


def finish(diag: dict, sg: dict, sc: dict, tcfg: dict, llm, reader: dict) -> dict:
    """The last two steps of a run, as the notebook and demo.py make them: the overall level by the rule above, then
    (setting l4_after_l3) the L4 check. Writes the result into the diagnosis: "overall_level" becomes the final level,
    "overall_level_stage7" keeps the value of the walk's own earlier rule, "overall" holds the calculation. Returns the
    record of the L4 check (see l4_check.check), with the components and shares added; None when the setting is off."""
    comp = components(diag, sg)
    got = overall_level(comp, bool((diag.get("root_cause") or {}).get("concept")))
    rec = None
    if tcfg.get("l4_after_l3"):
        import l4_check
        rec = l4_check.check(sc, sg, diag, comp, got["overall"], got["by"], {**tcfg, "l4_check_mode": tcfg.get("l4_check", "way")}, llm, reader)
        rec.update(components=comp, shares=got["shares"], coherent=got["coherent"],
                   settings={"l4_after_l3": True, "l4_check": tcfg.get("l4_check", "way"), "model": llm.model, "backend": llm.backend})
    diag["overall_level_stage7"] = diag.get("overall_level")
    diag["overall_level"] = rec["final"] if rec else got["overall"]
    diag["overall"] = {"rule": "LP_level_classified", "components": comp, "shares": got["shares"], "coherent": got["coherent"],
                       "largest_share": got["share_overall"], "base_level": got["overall"],
                       "decided_by": rec["by"] if rec else got["by"],
                       **({"l4_check": l4_check.summary(rec)} if rec else {})}
    return rec


def shares_text(r: dict) -> str:
    if not r["shares"]:
        return "no component"
    return ", ".join(f"{lv} {s:.2f}" for lv, s in r["shares"].items()) + ("; coherent" if r["coherent"] else "; LOW coherence")


def main(argv=None) -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--scenarios", required=True)
    ap.add_argument("--tag", default="")
    ap.add_argument("--processed", default=str(PROCESSED_DIR))
    ap.add_argument("--out", default=None, help="output path without extension (default results/overall_level[_<tag>])")
    tdef = load_config().get("traversal", {})
    ap.add_argument("--l4-after-l3", action=argparse.BooleanOptionalAction, default=bool(tdef.get("l4_after_l3")),
                    help="step 5, the L4 check after an overall level of L3 (asks the model; default from experiments/config.json)")
    ap.add_argument("--l4-check", choices=["way", "clause"], default=tdef.get("l4_check", "way"),
                    help="with --l4-after-l3: ask the model per L4 way (one question per answer) or per candidate clause (task or beyond?)")
    a = ap.parse_args(argv)
    default_mode = tdef.get("l4_check", "way")
    tag = f".{a.tag}" if a.tag else ""
    if a.l4_after_l3:
        import l4_check
        import traverse
        cfg_all = load_config()
        tcfg = {**traverse.DEFAULT_TRAVERSAL, **cfg_all.get("traversal", {}), "l4_after_l3": True, "l4_check_mode": a.l4_check}
        reader = reader_blocks(load_kg(ROOT / cfg_all["kg"] if cfg_all.get("kg") else KG_PATH))
        llm = traverse.LLM(tcfg)
    rows, n_overall, n_share, n_held, n_root, flagged = [], 0, 0, 0, 0, 0
    for sc in load_scenarios(a.scenarios):
        sid = sc["id"]
        f = Path(a.processed) / f"{sid}_diagnosis{tag}.json"
        if not f.exists():
            print(f"{sid}: no diagnosis ({f.name})")
            continue
        diag = json.loads(f.read_text(encoding="utf-8"))
        sg = json.loads((Path(a.processed) / f"{sid}_subgraph.json").read_text(encoding="utf-8"))
        exp = sc.get("expected") or {}
        comp = components(diag, sg)
        root = diag.get("root_cause") or {}
        got = overall_level(comp, bool(root.get("concept")))
        want = overall_level(exp.get("levels", {}), bool(exp.get("held")))
        base = got["overall"]
        if a.l4_after_l3:
            if not (diag.get("settings") or {}).get("l4_after_l3"):
                print(f"{sid}: note: this diagnosis was not made with --l4-after-l3 (L4 ways were offered in the walk)")
            rec = l4_check.check(sc, sg, diag, comp, base, got["by"], tcfg, llm, reader)
            rec.update(components=comp, shares=got["shares"], coherent=got["coherent"])
            rec["settings"] = {"l4_after_l3": True, "l4_check": a.l4_check, "model": llm.model, "backend": llm.backend}
            (Path(a.processed) / f"{sid}_l4check{'' if a.l4_check == default_mode else '_' + a.l4_check}{tag}.json").write_text(json.dumps(rec, indent=1, ensure_ascii=False), encoding="utf-8")
            got = {**got, "overall": rec["final"], "by": rec["by"]}
        held = sorted({h["misconception"] for h in diag.get("held_misconceptions", [])})
        ok = got["overall"] == want["overall"]
        ok_share = got["share_overall"] == want["share_overall"]
        ok_held = set(exp.get("held", [])) <= set(held) and bool(exp.get("held")) == bool(held)
        ok_root = (root.get("concept") or None) == exp.get("root")
        n_overall += ok
        n_share += ok_share
        n_held += ok_held
        n_root += ok_root
        flagged += got["coherent"] is False
        rows.append({
            "scenario": sid, "way tested": exp.get("way", ""),
            "components": ", ".join(f"{c} {lv}" for c, lv in comp.items()) or "none",
            "held": ", ".join(f"{h['misconception']} at {h['concept']}" for h in diag.get("held_misconceptions", [])) or "none",
            "root cause": (root.get("concept") or "none") + (f" / {root['misconception']}" if root.get("misconception") else ""),
            "overall": got["overall"] or "no level", "decided by": got["by"], "shares": shares_text(got),
            "expected overall": want["overall"] or "no level", "match": "yes" if ok else "NO",
            "expected held": ", ".join(exp.get("held", [])) or "none", "held match": "yes" if ok_held else "NO",
            "expected root": exp.get("root") or "none", "root match": "yes" if ok_root else "NO",
            "share rule alone": got["share_overall"] or "no level"})
        if a.l4_after_l3:
            rows[-1].update({"base level": base or "no level", "L4 check": l4_check.summary(rec), "final overall": got["overall"] or "no level"})
        print(f"{sid}: {rows[-1]['components']} -> {rows[-1]['overall']} ({got['by']}; {rows[-1]['shares']}) | expected {rows[-1]['expected overall']} "
              f"| {'match' if ok else 'NO MATCH'} | held {'ok' if ok_held else 'X'} | root {'ok' if ok_root else 'X'}")
        if a.l4_after_l3:
            print(f"    base {base or 'no level'} | L4 check: {rows[-1]['L4 check']} | final {rows[-1]['final overall']}")
    cols = ["scenario", "way tested", "components", "held", "root cause", "overall", "decided by", "shares", "expected overall", "match",
            "expected held", "held match", "expected root", "root match", "share rule alone"]
    if a.l4_after_l3:   # the three columns of step 5 stand where "overall" stood
        cols[cols.index("overall"):cols.index("overall") + 1] = ["base level", "L4 check", "final overall"]
    out = Path(a.out) if a.out else RESULTS_DIR / (f"overall_level_{a.tag}" if a.tag else "overall_level")
    out.parent.mkdir(parents=True, exist_ok=True)
    with open(out.with_suffix(".csv"), "w", newline="", encoding="utf-8") as fh:
        wr = csv.DictWriter(fh, fieldnames=cols, extrasaction="ignore")
        wr.writeheader()
        wr.writerows(rows)
    n = len(rows)
    tail = [f"Overall level matches the expected one: {n_overall} / {n}" + (" (final overall, after the L4 check)" if a.l4_after_l3 else ""),
            f"Held misconceptions match: {n_held} / {n}",
            f"Root cause matches: {n_root} / {n}",
            f"Flagged for LOW coherence: {flagged} / {n}",
            f"For comparison, the share rule alone matches: {n_share} / {n}"]
    md = ["| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)] + ["| " + " | ".join(r[c] for c in cols) + " |" for r in rows] + [""] + [t + "  " for t in tail]
    out.with_suffix(".md").write_text(NL.join(md) + NL, encoding="utf-8")
    print(NL.join(tail))


if __name__ == "__main__":
    main()
