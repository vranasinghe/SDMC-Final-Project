"""Run Lighthouse (via npx, installed Edge) on a set of pages and summarise — one audit at a time,
each with a hard timeout so a hung browser cannot stall the run.

    python -I tests/lighthouse_run.py <label> [--pages index.html services/tax-advisory.html contact.html]
                                      [--base http://localhost:8080] [--out ../docs/perf/lighthouse]

Requires `npx lighthouse@12.6.0` (fetched into the npm cache on first use) and Microsoft Edge.
Scores are Lighthouse defaults: mobile = simulated slow 4G + 4x CPU slowdown; desktop preset.
Results are local-machine measurements; they vary run to run and are not production field data.
"""
import argparse, json, os, pathlib, subprocess, sys
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

ap = argparse.ArgumentParser()
ap.add_argument("label")
ap.add_argument("--pages", nargs="*", default=["index.html", "services/tax-advisory.html", "contact.html"])
ap.add_argument("--base", default="http://localhost:8080")
ap.add_argument("--out", default="../docs/perf/lighthouse")
ap.add_argument("--timeout", type=int, default=240)
args = ap.parse_args()
out = pathlib.Path(args.out); out.mkdir(parents=True, exist_ok=True)
edge = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
SYS32 = os.path.join(os.environ.get("SystemRoot", r"C:\Windows"), "System32")
# chrome-launcher shells out to `taskkill` to close the browser; without System32 on PATH it cannot,
# the browser stays open and Lighthouse never exits (observed on this machine).
env = dict(os.environ, CHROME_PATH=edge, PATH=SYS32 + os.pathsep + os.environ.get("PATH", ""))
TASKKILL = os.path.join(SYS32, "taskkill.exe")
rows = []
for pg in args.pages:
    for preset in ("mobile", "desktop"):
        name = f"{args.label}_{pg.replace('/', '_').replace('.', '_')}_{preset}.json"
        cmd = ["npx", "--yes", "lighthouse@12.6.0", f"{args.base.rstrip('/')}/{pg}", "--quiet",
               "--chrome-flags=--headless=new --no-first-run --no-default-browser-check",
               "--only-categories=performance,accessibility,best-practices,seo",
               "--output=json", f"--output-path={out / name}"]
        if preset == "desktop":
            cmd.insert(4, "--preset=desktop")
        proc = subprocess.Popen(cmd, env=env, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                                shell=(os.name == "nt"))
        try:
            proc.wait(timeout=args.timeout)
        except subprocess.TimeoutExpired:
            # kill the WHOLE tree (npx -> node lighthouse -> headless Edge); killing only the shell leaves orphans
            if os.name == "nt":
                subprocess.run([TASKKILL, "/T", "/F", "/PID", str(proc.pid)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            else:
                proc.kill()
            if not (out / name).exists():
                rows.append((pg, preset, "TIMEOUT")); print(f"{pg} {preset}: TIMEOUT after {args.timeout}s"); continue
            print(f"  ({pg} {preset}: process had to be killed after the report was written)")
        try:
            d = json.loads((out / name).read_text(encoding="utf-8"))
        except Exception as e:
            rows.append((pg, preset, f"no report ({e})")); print(f"{pg} {preset}: no report"); continue
        if d.get("runtimeError"):
            rows.append((pg, preset, d["runtimeError"].get("code"))); print(pg, preset, "runtime error", d["runtimeError"]); continue
        c, a = d["categories"], d["audits"]
        sc = {k: (round(v["score"] * 100) if v["score"] is not None else None) for k, v in c.items()}
        m = {k: a[k]["displayValue"].replace("\u00a0", " ") for k in ("first-contentful-paint", "largest-contentful-paint", "total-blocking-time", "cumulative-layout-shift")}
        rows.append((pg, preset, sc, m))
        print(f"{pg:28} {preset:7} perf {sc['performance']:>3} | a11y {sc['accessibility']:>3} | bp {sc['best-practices']:>3} | seo {sc['seo']:>3} "
              f"| FCP {m['first-contentful-paint']} LCP {m['largest-contentful-paint']} TBT {m['total-blocking-time']} CLS {m['cumulative-layout-shift']}")
(out / f"summary-{args.label}.json").write_text(json.dumps(rows, indent=1))
