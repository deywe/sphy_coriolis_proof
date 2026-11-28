"""
SPHY Secure Parquet Telemetry Auditor & 3x2 Visual Renderer (Zero-Math Validator)
Author: DEYWE OKABE HARPIA QUANTUM DEEPTECH BLACK SWAN RESEARCHer
Language: Python 3.10+ (NumPy, Matplotlib, Pandas, Tkinter)

Description:
Opens a telemetry dataset (.parquet or .csv) via graphical file dialog,
verifies the chained SHA-512 cryptographic integrity frame-by-frame (including
embedded spatial grids, GHZ wave curves, and rejected p=1.0 noise channels),
and renders the exact 6-panel (3 rows x 2 columns) dashboard with zero core math.
"""

import base64
import hashlib
import json
from pathlib import Path
import tkinter as tk
from tkinter import filedialog, messagebox
import zlib

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

GENESIS_HASH = "GENESIS_SPHY_GHZ_SHA512"


def select_telemetry_file_ui() -> Path | None:
    """Abre janela gráfica nativa para seleção do arquivo Parquet ou CSV."""
    root = tk.Tk()
    root.withdraw()
    root.attributes("-topmost", True)

    file_path = filedialog.askopenfilename(
        title="Selecione o arquivo de telemetria SPHY (.parquet)",
        filetypes=[
            ("Arquivos Parquet", "*.parquet"),
            ("Arquivos CSV (Fallback)", "*.csv"),
            ("Todos os arquivos", "*.*"),
        ],
    )
    root.destroy()

    if not file_path:
        return None
    return Path(file_path)


def unpack_array_b64(b64_str: str, shape: tuple[int, ...]) -> np.ndarray:
    """Descomprime matrizes e curvas pré-renderizadas armazenadas no Parquet."""
    raw = zlib.decompress(base64.b64decode(b64_str.encode("ascii")))
    return np.frombuffer(raw, dtype=np.float32).reshape(shape)


def compute_chained_sha512(prev_hash: str, payload: dict) -> str:
    """Recalcula o hash SHA-512 canônico para auditoria criptográfica."""
    canonical = json.dumps(payload, sort_keys=True, separators=(",", ":"), default=str)
    material = f"{prev_hash}|{canonical}".encode("utf-8")
    return hashlib.sha512(material).hexdigest()


def verify_sha512_chain(
    df: pd.DataFrame, genesis_hash: str = GENESIS_HASH
) -> tuple[bool, int | None, str]:
    """Audita toda a cadeia SHA-512 frame a frame, incluindo os canais de ruído."""
    if df.empty:
        return False, None, "O arquivo selecionado está vazio."

    required_cols = {
        "frame", "time_s", "atomic_timestamp_ns", "atomic_timestamp_iso",
        "grid_size", "wave_points", "winding_q", "mean_amplitude",
        "max_velocity", "circulation_numerical", "circulation_theoretical",
        "coherence_index", "variance_index", "imposed_phase_rad",
        "bit_flip_p", "thermal_noise_p", "thermal_noise_rejected",
        "bit_flip_rejected", "noise_rejection_efficiency",
        "qb01_state", "qb02_state", "qb03_state", "qb01_wave", "qb02_wave",
        "qb03_wave", "qb01_prob_one", "qb02_prob_one", "qb03_prob_one",
        "ghz_fidelity", "ghz_parity_even", "noether_charge",
        "er_epr_correlation", "entropia_shannon",
        "tensor_gravitacional_einstein", "novel_plasma_iter_cern",
        "entropia_von_neumann", "bell_chsh", "phase_decoherence",
        "action_density", "grid_x_b64", "grid_y_b64", "field_theta_b64",
        "field_rho_b64", "field_vx_b64", "field_vy_b64",
        "ghz_phase_domain_b64", "ghz_w1_curve_b64", "ghz_w2_curve_b64",
        "ghz_w3_curve_b64", "noise_thermal_qb01_b64", "noise_thermal_qb02_b64",
        "noise_thermal_qb03_b64", "noise_bitflip_qb01_b64",
        "noise_bitflip_qb02_b64", "noise_bitflip_qb03_b64",
        "prev_sha512_hash", "sha512_hash",
    }

    missing = required_cols - set(df.columns)
    if missing:
        return False, None, f"Estrutura inválida. Colunas ausentes: {sorted(missing)}"

    expected_prev = genesis_hash
    for _, row in df.iterrows():
        frame_val = int(row["frame"])
        stored_hash = str(row["sha512_hash"])
        stored_prev = str(row["prev_sha512_hash"])

        if stored_prev != expected_prev:
            return (
                False,
                frame_val,
                f"Quebra de encadeamento (prev_sha512_hash divergente) no frame {frame_val}.",
            )

        payload = {
            "frame": int(row["frame"]),
            "time_s": float(row["time_s"]),
            "atomic_timestamp_ns": int(row["atomic_timestamp_ns"]),
            "atomic_timestamp_iso": str(row["atomic_timestamp_iso"]),
            "grid_size": int(row["grid_size"]),
            "wave_points": int(row["wave_points"]),
            "winding_q": int(row["winding_q"]),
            "mean_amplitude": float(row["mean_amplitude"]),
            "max_velocity": float(row["max_velocity"]),
            "circulation_numerical": float(row["circulation_numerical"]),
            "circulation_theoretical": float(row["circulation_theoretical"]),
            "coherence_index": float(row["coherence_index"]),
            "variance_index": float(row["variance_index"]),
            "imposed_phase_rad": float(row["imposed_phase_rad"]),
            "bit_flip_p": float(row["bit_flip_p"]),
            "thermal_noise_p": float(row["thermal_noise_p"]),
            "thermal_noise_rejected": float(row["thermal_noise_rejected"]),
            "bit_flip_rejected": int(row["bit_flip_rejected"]),
            "noise_rejection_efficiency": float(row["noise_rejection_efficiency"]),
            "qb01_state": int(row["qb01_state"]),
            "qb02_state": int(row["qb02_state"]),
            "qb03_state": int(row["qb03_state"]),
            "qb01_wave": float(row["qb01_wave"]),
            "qb02_wave": float(row["qb02_wave"]),
            "qb03_wave": float(row["qb03_wave"]),
            "qb01_prob_one": float(row["qb01_prob_one"]),
            "qb02_prob_one": float(row["qb02_prob_one"]),
            "qb03_prob_one": float(row["qb03_prob_one"]),
            "ghz_fidelity": float(row["ghz_fidelity"]),
            "ghz_parity_even": int(row["ghz_parity_even"]),
            "noether_charge": float(row["noether_charge"]),
            "er_epr_correlation": float(row["er_epr_correlation"]),
            "entropia_shannon": float(row["entropia_shannon"]),
            "tensor_gravitacional_einstein": float(row["tensor_gravitacional_einstein"]),
            "novel_plasma_iter_cern": float(row["novel_plasma_iter_cern"]),
            "entropia_von_neumann": float(row["entropia_von_neumann"]),
            "bell_chsh": float(row["bell_chsh"]),
            "phase_decoherence": float(row["phase_decoherence"]),
            "action_density": float(row["action_density"]),
            "grid_x_b64": str(row["grid_x_b64"]),
            "grid_y_b64": str(row["grid_y_b64"]),
            "field_theta_b64": str(row["field_theta_b64"]),
            "field_rho_b64": str(row["field_rho_b64"]),
            "field_vx_b64": str(row["field_vx_b64"]),
            "field_vy_b64": str(row["field_vy_b64"]),
            "ghz_phase_domain_b64": str(row["ghz_phase_domain_b64"]),
            "ghz_w1_curve_b64": str(row["ghz_w1_curve_b64"]),
            "ghz_w2_curve_b64": str(row["ghz_w2_curve_b64"]),
            "ghz_w3_curve_b64": str(row["ghz_w3_curve_b64"]),
            "noise_thermal_qb01_b64": str(row["noise_thermal_qb01_b64"]),
            "noise_thermal_qb02_b64": str(row["noise_thermal_qb02_b64"]),
            "noise_thermal_qb03_b64": str(row["noise_thermal_qb03_b64"]),
            "noise_bitflip_qb01_b64": str(row["noise_bitflip_qb01_b64"]),
            "noise_bitflip_qb02_b64": str(row["noise_bitflip_qb02_b64"]),
            "noise_bitflip_qb03_b64": str(row["noise_bitflip_qb03_b64"]),
        }

        recalculated = compute_chained_sha512(expected_prev, payload)
        if recalculated != stored_hash:
            return (
                False,
                frame_val,
                f"Assinatura SHA-512 adulterada ou corrompida no frame {frame_val}.",
            )

        expected_prev = stored_hash

    return True, None, f"Cadeia SHA-512 íntegra ({len(df)} frames auditados com sucesso)."


def render_validated_snapshot(df: pd.DataFrame, source_path: Path, frame_idx: int = 0) -> None:
    """Renderiza os 6 painéis (3 linhas x 2 colunas) a partir dos buffers validados."""
    row = df.iloc[frame_idx]
    t = float(row["time_s"])
    q = int(row["winding_q"])
    coherence_idx = float(row["coherence_index"])
    variance_idx = float(row["variance_index"])
    g_size = int(row["grid_size"])
    w_pts = int(row["wave_points"])

    grid_shape = (g_size, g_size)
    wave_shape = (w_pts,)

    X = unpack_array_b64(str(row["grid_x_b64"]), grid_shape)
    Y = unpack_array_b64(str(row["grid_y_b64"]), grid_shape)
    theta_mod = unpack_array_b64(str(row["field_theta_b64"]), grid_shape)
    rho = unpack_array_b64(str(row["field_rho_b64"]), grid_shape)
    Vx = unpack_array_b64(str(row["field_vx_b64"]), grid_shape)
    Vy = unpack_array_b64(str(row["field_vy_b64"]), grid_shape)

    phase_domain = unpack_array_b64(str(row["ghz_phase_domain_b64"]), wave_shape)
    w1 = unpack_array_b64(str(row["ghz_w1_curve_b64"]), wave_shape)
    w2 = unpack_array_b64(str(row["ghz_w2_curve_b64"]), wave_shape)
    w3 = unpack_array_b64(str(row["ghz_w3_curve_b64"]), wave_shape)

    th_qb01 = unpack_array_b64(str(row["noise_thermal_qb01_b64"]), wave_shape)
    th_qb02 = unpack_array_b64(str(row["noise_thermal_qb02_b64"]), wave_shape)
    th_qb03 = unpack_array_b64(str(row["noise_thermal_qb03_b64"]), wave_shape)

    bf_qb01 = unpack_array_b64(str(row["noise_bitflip_qb01_b64"]), wave_shape)
    bf_qb02 = unpack_array_b64(str(row["noise_bitflip_qb02_b64"]), wave_shape)
    bf_qb03 = unpack_array_b64(str(row["noise_bitflip_qb03_b64"]), wave_shape)

    fig, axes = plt.subplots(3, 2, figsize=(16, 15))
    ax_fase, ax_nucleo = axes[0, 0], axes[0, 1]
    ax_metricas, ax_qubits = axes[1, 0], axes[1, 1]
    ax_thermal, ax_bitflip = axes[2, 0], axes[2, 1]

    # Linha 1, Coluna 1: Mapa de fase e campo de velocidades
    c1 = ax_fase.contourf(X, Y, theta_mod, 50, cmap="twilight")
    fig.colorbar(c1, ax=ax_fase, label=r"Fase SPHY $\theta$ (rad)")
    step = 5
    ax_fase.quiver(
        X[::step, ::step],
        Y[::step, ::step],
        Vx[::step, ::step],
        Vy[::step, ::step],
        color="white",
        alpha=0.7,
    )
    ax_fase.set_title(f"Vórtice de Fase (q = {q}) & Campo de Velocidades (t={t:.2f}s)")
    ax_fase.set_xlabel("X")
    ax_fase.set_ylabel("Y")
    ax_fase.set_aspect("equal")

    # Linha 1, Coluna 2: Perfil de densidade de amplitude do núcleo
    c2 = ax_nucleo.contourf(X, Y, rho, 50, cmap="magma")
    fig.colorbar(c2, ax=ax_nucleo, label=r"Amplitude $\rho(r)$")
    ax_nucleo.set_title("Núcleo Singular Depletado do Vórtice SPHY")
    ax_nucleo.set_xlabel("X")
    ax_nucleo.set_ylabel("Y")
    ax_nucleo.set_aspect("equal")

    # Linha 2, Coluna 1: Impressão das métricas auditadas
    ax_metricas.axis("off")
    texto_metricas = (
        f"MÉTRICAS DO CAMPO & INFORMAÇÃO (t = {t:.2f}s)\n"
        f"Coerência: {coherence_idx*100:.4f}% | Variância: {variance_idx:.4f}\n"
        f"Bit-Flip p={float(row['bit_flip_p']):.1f} (Ignorado) | Térmico p={float(row['thermal_noise_p']):.1f} (Ignorado)\n"
        f"{'-' * 58}\n"
        f"noether_charge               : {float(row['noether_charge']):.6f}\n"
        f"er_epr_correlation           : {float(row['er_epr_correlation']):.6f}\n"
        f"entropia_shannon             : {float(row['entropia_shannon']):.6f}\n"
        f"tensor_gravitacional_einstein: {float(row['tensor_gravitacional_einstein']):.6f}\n"
        f"novel_plasma_iter_cern       : {float(row['novel_plasma_iter_cern']):.6f}\n"
        f"entropia_von_neumann         : {float(row['entropia_von_neumann']):.6f}\n"
        f"bell_chsh                    : {float(row['bell_chsh']):.6f}\n"
        f"phase_decoherence            : {float(row['phase_decoherence']):.6f}\n"
        f"action_density               : {float(row['action_density']):.6f}\n"
        f"{'-' * 58}\n"
        f"SHA-512 [AUDITADO OK]: {str(row['sha512_hash'])[:32]}..."
    )
    ax_metricas.text(
        0.04,
        0.96,
        texto_metricas,
        transform=ax_metricas.transAxes,
        va="top",
        ha="left",
        fontsize=9.5,
        family="monospace",
        bbox={"boxstyle": "round,pad=0.6", "facecolor": "#11161d", "edgecolor": "#38bdf8", "alpha": 0.95},
        color="#e2e8f0",
    )
    ax_metricas.set_title("Impressão de Métricas SPHY / Quânticas")

    # Linha 2, Coluna 2: Função de onda emaranhada GHZ protegida
    ax_qubits.plot(phase_domain, w1, color="#00f0ff", linewidth=2.0, label="qb01 (Onda GHZ Protegida)")
    ax_qubits.plot(phase_domain, w2, color="#ff4fd8", linewidth=2.0, label="qb02 (Onda GHZ Protegida)")
    ax_qubits.plot(phase_domain, w3, color="#facc15", linewidth=2.0, label="qb03 (Onda GHZ Protegida)")
    ax_qubits.axhline(0.0, color="#94a3b8", linestyle=":", linewidth=1.0, label="Limiar Crista/Vale")
    ax_qubits.set_title(
        f"Função de Onda Emaranhada GHZ (qb01, qb02, qb03)\n"
        f"Coerência: {coherence_idx*100:.4f}% • Variância: {variance_idx:.4f}"
    )
    ax_qubits.set_xlabel("Ângulo de Fase Determinístico (rad)")
    ax_qubits.set_ylabel("Amplitude de Onda ψ_GHZ")
    ax_qubits.set_ylim(-1.15, 1.15)
    ax_qubits.grid(True, linestyle="--", alpha=0.3)
    ax_qubits.legend(loc="best", fontsize=8)

    # Linha 3, Coluna 1: Ruído Térmico Rejeitado (p = 1.0)
    ax_thermal.plot(phase_domain, th_qb01, color="#ef4444", alpha=0.85, linewidth=1.2, label="Térmico qb01 (Rejeitado)")
    ax_thermal.plot(phase_domain, th_qb02, color="#f97316", alpha=0.75, linewidth=1.2, label="Térmico qb02 (Rejeitado)")
    ax_thermal.plot(phase_domain, th_qb03, color="#a855f7", alpha=0.75, linewidth=1.2, label="Térmico qb03 (Rejeitado)")
    ax_thermal.axhline(0.0, color="#64748b", linestyle=":", linewidth=1.0)
    ax_thermal.set_title("Canal Isolado: Ruído Térmico Externo Rejeitado (p = 1.0)")
    ax_thermal.set_xlabel("Ângulo de Fase Determinístico (rad)")
    ax_thermal.set_ylabel("Perturbação Térmica Δψ")
    ax_thermal.set_ylim(-1.5, 1.5)
    ax_thermal.grid(True, linestyle="--", alpha=0.3)
    ax_thermal.legend(loc="best", fontsize=8)

    # Linha 3, Coluna 2: Bit-Flip Rejeitado (p = 1.0)
    ax_bitflip.step(phase_domain, bf_qb01, where="mid", color="#38bdf8", alpha=0.85, linewidth=1.3, label="Bit-Flip qb01 (p=1.0)")
    ax_bitflip.step(phase_domain, bf_qb02 * 0.85, where="mid", color="#fb7185", alpha=0.85, linewidth=1.3, label="Bit-Flip qb02 (p=1.0)")
    ax_bitflip.step(phase_domain, bf_qb03 * 0.70, where="mid", color="#fde047", alpha=0.85, linewidth=1.3, label="Bit-Flip qb03 (p=1.0)")
    ax_bitflip.axhline(0.0, color="#64748b", linestyle=":", linewidth=1.0)
    ax_bitflip.set_title("Canal Isolado: Pulsos de Bit-Flip Interceptados (p = 1.0)")
    ax_bitflip.set_xlabel("Ângulo de Fase Determinístico (rad)")
    ax_bitflip.set_ylabel("Pulso de Inversão (±1)")
    ax_bitflip.set_ylim(-1.35, 1.35)
    ax_bitflip.grid(True, linestyle="--", alpha=0.3)
    ax_bitflip.legend(loc="best", fontsize=8)

    output_png = source_path.with_suffix(".verified_snapshot.png")
    plt.tight_layout()
    plt.savefig(output_png, dpi=150)
    print(f"[+] Snapshot visual 3x2 auditado salvo em: {output_png}")
    plt.show()


def main() -> None:
    print("=== SPHY Secure Parquet Validator & 3x2 Viewer (Zero-Math Core-Protected) ===")
    file_path = select_telemetry_file_ui()

    if file_path is None:
        print("[!] Seleção cancelada pelo usuário.")
        return

    print(f"[*] Lendo telemetria de: {file_path}")
    try:
        if file_path.suffix.lower() == ".csv":
            df = pd.read_csv(file_path)
        else:
            df = pd.read_parquet(file_path)
    except Exception as exc:
        root = tk.Tk()
        root.withdraw()
        messagebox.showerror("Erro de Leitura", f"Falha ao abrir o arquivo:\n{exc}")
        root.destroy()
        raise

    is_valid, _, status_msg = verify_sha512_chain(df)
    if not is_valid:
        print(f"[ERRO DE INTEGRIDADE] {status_msg}")
        root = tk.Tk()
        root.withdraw()
        messagebox.showerror("Falha na Validação SHA-512", status_msg)
        root.destroy()
        return

    print(f"[+] {status_msg}")
    print(f"[+] Timestamp Inicial : {df.iloc[0]['atomic_timestamp_iso']}")
    print(f"[+] Timestamp Final   : {df.iloc[-1]['atomic_timestamp_iso']}")
    print(f"[+] Hash SHA-512 Final: {df.iloc[-1]['sha512_hash']}")

    render_validated_snapshot(df, source_path=file_path, frame_idx=0)


if __name__ == "__main__":
    main()
