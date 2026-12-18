#!/usr/bin/env python3
import csv
import hashlib
import json
import math
from pathlib import Path


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def is_ndbc_missing(col: str, v: float) -> bool:
    if not math.isfinite(v):
        return True
    if col == "BAR":
        return v >= 9000.0
    if col == "WSPD":
        return v >= 90.0
    return v >= 99.0


def load_ndbc_column(path: Path, col: str, limit: int) -> list[float]:
    vals = []
    with path.open("r", encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            raw = (row.get(col) or "").strip()
            if not raw or raw.upper() in {"MM", "NA", "NAN", "NULL"}:
                continue
            try:
                v = float(raw)
            except ValueError:
                continue
            if is_ndbc_missing(col, v):
                continue
            vals.append(v)
            if len(vals) >= limit:
                break
    return vals


def norm01(xs: list[float]) -> list[float]:
    if not xs:
        return []
    lo, hi = min(xs), max(xs)
    return [0.5] * len(xs) if math.isclose(hi, lo) else [(x - lo) / (hi - lo) for x in xs]


def pearson(a: list[float], b: list[float]) -> float:
    n = min(len(a), len(b))
    if n < 2:
        return 0.0
    ma, mb = sum(a[:n]) / n, sum(b[:n]) / n
    num = sum((a[i] - ma) * (b[i] - mb) for i in range(n))
    da = math.sqrt(sum((a[i] - ma) ** 2 for i in range(n)))
    db = math.sqrt(sum((b[i] - mb) ** 2 for i in range(n)))
    return 0.0 if (da == 0.0 or db == 0.0) else num / (da * db)


def rmse(a: list[float], b: list[float]) -> float:
    n = min(len(a), len(b))
    if n == 0:
        return 0.0
    return math.sqrt(sum((a[i] - b[i]) ** 2 for i in range(n)) / n)


def main() -> None:
    json_path = Path("data/sphy_coriolis_300_frames.json")
    csv_path = Path("data/ndbc_41046.csv")

    payload = json.loads(json_path.read_text(encoding="utf-8"))
    frames = payload.get("frames", [])
    real_vals = load_ndbc_column(csv_path, "WSPD", len(frames))
    n_real = norm01(real_vals)

    fields = [
        "phase_entropy",
        "poynting_magnitude",
        "effective_temperature",
        "thermal_noise_rejected",
        "coherence_index",
        "variance_index",
    ]

    summary = {
        "telemetry_path": str(json_path),
        "external_csv_path": str(csv_path),
        "telemetry_sha256": sha256_file(json_path),
        "external_csv_sha256": sha256_file(csv_path),
        "frames_count": len(frames),
        "external_samples": len(real_vals),
        "fields": {},
    }

    for k in fields:
        serie = [float(fr[k]) for fr in frames if k in fr]
        if len(serie) < 2:
            continue
        is_constant = math.isclose(min(serie), max(serie))
        n_serie = norm01(serie)
        summary["fields"][k] = {
            "min": min(serie),
            "max": max(serie),
            "constant_across_window": is_constant,
            "pearson_vs_wspd": None if is_constant else round(pearson(n_real, n_serie), 6),
            "rmse_norm_vs_wspd": round(rmse(n_real, n_serie), 6),
        }

    out = Path("blackbox_comparison.json")
    out.write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()

