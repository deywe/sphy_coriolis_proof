#!/usr/bin/env python3
import csv
import hashlib
import json
import math
from pathlib import Path

src = Path("data/historical/katrina_42040_2005-08-28_29.csv")
out = Path("data/historical/katrina_42040_summary.json")

wspd_vals = []
bar_vals = []

with src.open("r", encoding="utf-8", newline="") as f:
    for row in csv.DictReader(f):
        stamp = f"{row['YYYY']}-{row['MM']}-{row['DD']} {row['hh']}:{row['mm']}Z"
        try:
            w = float((row.get("WSPD") or "").strip())
            if math.isfinite(w) and w < 90.0:
                wspd_vals.append((w, stamp))
        except ValueError:
            pass
        try:
            b = float((row.get("BAR") or "").strip())
            if math.isfinite(b) and b < 9000.0:
                bar_vals.append((b, stamp))
        except ValueError:
            pass

w_only = [v for v, _ in wspd_vals]
b_only = [v for v, _ in bar_vals]

w_rms = math.sqrt(sum(v * v for v in w_only) / len(w_only)) if w_only else None
wind_energy_proxy = sum(v * v for v in w_only) if w_only else None
wind_energy_mean_proxy = (wind_energy_proxy / len(w_only)) if w_only else None

bar_max = max(bar_vals, key=lambda x: x[0]) if bar_vals else None
bar_min = min(bar_vals, key=lambda x: x[0]) if bar_vals else None
delta_bar = (bar_min[0] - bar_max[0]) if (bar_min and bar_max) else None

summary = {
    "source_csv": str(src),
    "sha256": hashlib.sha256(src.read_bytes()).hexdigest(),
    "records": {
        "wspd_n": len(w_only),
        "bar_n": len(b_only),
    },
    "wspd_rms_m_s": w_rms,
    "wind_energy_proxy_sum_m2_s2": wind_energy_proxy,
    "wind_energy_proxy_mean_m2_s2": wind_energy_mean_proxy,
    "bar_hpa": {
        "max": bar_max[0] if bar_max else None,
        "max_at": bar_max[1] if bar_max else None,
        "min": bar_min[0] if bar_min else None,
        "min_at": bar_min[1] if bar_min else None,
        "delta_min_minus_max": delta_bar,
    },
}

out.write_text(json.dumps(summary, indent=2), encoding="utf-8")
print(json.dumps(summary, indent=2))
