"""Run a whole scenario file through the pipeline of the notebook, one scenario after the other, and build each run's folder.

    python src/run_all.py --scenarios data/raw/scenarios_40.json                                   # MY01 to MY40
    python src/run_all.py --scenarios data/raw/scenarios_loop_LP.json --rule-fixes --lp            # LP01 to LP20
    python src/run_all.py --scenarios data/raw/scenarios_40.json MY17 MY37                         # only these

For each scenario this calls demo.run (Stage 1, the walk, the overall level and the L4 check, the figures, the step
report and its HTML page: exactly what the notebook runs) and then builds the scenario's folder as upload.py does,
without committing. Model replies come from experiments/llm_cache where the prompt is unchanged; a changed prompt is
asked from the model.

MY runs go to scenario_explanations/runs/<id>/ (README.md = the step report). With --lp the runs go to
LP_level_classified/runs/<id>/, whose README.md explains how the overall level was arrived at (level_page.py).
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")

sys.path.insert(0, str(Path(__file__).resolve().parent))
import demo  # noqa: E402
import level_page  # noqa: E402
import upload  # noqa: E402
from utils import PROCESSED_DIR, RESULTS_DIR, ROOT, load_scenarios  # noqa: E402


def main(argv=None) -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("ids", nargs="*", help="scenario ids (default: every scenario of the file)")
    ap.add_argument("--scenarios", required=True)
    ap.add_argument("--rule-fixes", action="store_true", help="the setting rule_fixes (the LP set is run with it)")
    ap.add_argument("--lp", action="store_true", help="write to LP_level_classified/runs, with the overall-level page as README.md")
    a = ap.parse_args(argv)
    runs = "LP_level_classified/runs" if a.lp else upload.RUNS
    extra = {"rule_fixes": True} if a.rule_fixes else None
    for sc in load_scenarios(a.scenarios):
        sid = sc["id"]
        if a.ids and sid not in a.ids:
            continue
        demo.run(sid, sc, open_browser=False, verbose=False, extra=extra)
        upload.run_notebook(sid, runs)
        folder = upload.scenario_folder(sid, runs, readme=not a.lp)
        if a.lp:
            sg = json.loads((PROCESSED_DIR / f"{sid}_subgraph.json").read_text(encoding="utf-8"))
            diag = json.loads((PROCESSED_DIR / f"{sid}_diagnosis.json").read_text(encoding="utf-8"))
            rec = json.loads((PROCESSED_DIR / f"{sid}_l4check.json").read_text(encoding="utf-8"))
            figs = sorted((RESULTS_DIR / "viewer").glob(f"{sid}_figure*.png"))
            (folder / "README.md").write_text(level_page.page(sid, sc, sg, diag, rec, figs[-1].name.replace(f"{sid}_", "") if figs else None), encoding="utf-8")
        print(f"{sid}: folder {folder.relative_to(ROOT)}", flush=True)


if __name__ == "__main__":
    main()
