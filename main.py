"""Plan RAM upgrades for workstations from memory usage data.

Usage: python3 main.py sample.csv
CSV columns: hostname,installed_ram_gb,avg_used_gb,peak_used_gb,
free_slots. Peak usage of 85% or more means UPGRADE NOW, 70-84%
means PLAN UPGRADE, below 70% is OK. The recommended size is the
smallest standard size (8/16/32/64/128 GB) that is both larger than
the installed RAM and at least 25% above peak usage. With no free
slots the modules must be replaced; otherwise a module can be added.
Results are sorted by peak usage, highest first.
"""
import argparse, csv, sys

SIZES = [8, 16, 32, 64, 128]

def recommend(installed, peak):
    target = peak * 1.25
    for size in SIZES:
        if size > installed and size >= target:
            return size
    return None

def plan(rows):
    out = []
    skipped = 0
    for row in rows:
        try:
            hostname = row["hostname"].strip()
            installed = float(row["installed_ram_gb"])
            avg = float(row["avg_used_gb"])
            peak = float(row["peak_used_gb"])
            slots = int(row["free_slots"])
            if not hostname or installed <= 0 or peak < 0 or slots < 0:
                raise ValueError("bad workstation")
        except (KeyError, AttributeError, ValueError, TypeError):
            skipped += 1
            continue
        pct = peak / installed * 100
        if pct >= 85:
            verdict = "UPGRADE NOW"
        elif pct >= 70:
            verdict = "PLAN UPGRADE"
        else:
            verdict = "OK"
        size = recommend(installed, peak) if verdict != "OK" else None
        out.append({"hostname": hostname, "installed": installed,
                    "peak": peak, "pct": pct, "slots": slots,
                    "verdict": verdict, "recommended": size})
    out.sort(key=lambda w: -w["pct"])
    return out, skipped

def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path")
    args = parser.parse_args(argv)
    with open(args.path, newline="", encoding="utf-8") as f:
        results, skipped = plan(list(csv.DictReader(f)))
    for r in results:
        line = (f"{r['hostname']}: {r['verdict']} - peak "
                f"{r['peak']:.1f}/{r['installed']:.0f} GB ({r['pct']:.1f}%)")
        if r["recommended"] is not None:
            if r["slots"] == 0:
                note = "replace modules: no free slots"
            else:
                note = f"add a module: {r['slots']} free slot(s)"
            line += f" - recommend {r['recommended']} GB ({note})"
        print(line)
    counts = {v: sum(1 for r in results if r["verdict"] == v)
              for v in ("UPGRADE NOW", "PLAN UPGRADE", "OK")}
    print(f"{counts['UPGRADE NOW']} upgrade now, "
          f"{counts['PLAN UPGRADE']} plan upgrade, {counts['OK']} ok out of "
          f"{len(results)} workstation(s).")
    if skipped:
        print(f"Skipped {skipped} invalid row(s).")
    return 0

if __name__ == "__main__":
    sys.exit(main())
