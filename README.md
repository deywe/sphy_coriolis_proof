# SPHY Gravitational-Coriolis Telemetry Auditor & Zero-Math Validator

[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/)
[![Integrity SHA-512](https://img.shields.io/badge/Integrity-Chained%20SHA--512-22c55e.svg)](#cryptographic-integrity-protocol)
[![Coherence Lock](https://img.shields.io/badge/GHZ%20Coherence-99.9999%25-0284c7.svg)](#theoretical-framework-generalized-sphy-operators)
[![Noise Immunity](https://img.shields.io/badge/Bit--Flip%20%26%20Thermal-p%3D1.0%20Rejected-f59e0b.svg)](#dataset-schema--noise-rejection-channels)

An independent, **zero-math cryptographic auditor and visual reconstructor** (`validador_coriolis_parquet.py`) designed to verify the integrity of SPHY Gravitational-Coriolis Vortex & 3-Qubit GHZ telemetry datasets (`.parquet`).

To safeguard proprietary core simulation kernels while ensuring full empirical reproducibility, this repository exposes **no internal physics equations or quantum state-evolution engines**. Instead, `validador_coriolis_parquet.py` audits a recursive **SHA-512 hash chain** stamped with nanosecond UTC atomic timestamps and renders the 6-panel ($3 \times 2$) diagnostic dashboard directly from cryptographically sealed telemetry buffers.

---

## Repository Structure

```text
├── validador_coriolis_parquet.py   # Graphical UI auditor & zero-math 3x2 visual renderer
├── sphy_vortex_telemetry.parquet   # Cryptographically sealed telemetry dataset (30 frames)
├── requirements.txt                # Python dependencies
└── README.md                       # Technical documentation & generalized formulation
```

---

## Requirements & Installation

### 1. `requirements.txt`
```text
numpy>=1.24.0
pandas>=2.0.0
pyarrow>=14.0.0
matplotlib>=3.7.0
```

*(Note: `tkinter`, `hashlib`, `zlib`, `base64`, and `json` are part of the Python 3.10+ standard library. On Debian/Ubuntu/Pop!_OS Linux distributions, ensure the native GUI toolkit is installed via `sudo apt install python3-tk`.)*

### 2. Environment Setup
```bash
pip install -r requirements.txt
```

### 3. Running the Auditor
```bash
python validador_coriolis_parquet.py
```
1. A native file dialog will open prompting you to select `sphy_vortex_telemetry.parquet`.
2. The validator verifies the entire **SHA-512 hash chain** from `GENESIS_SPHY_GHZ_SHA512` through the final frame.
3. If any single bit in the metrics, timestamps, noise channels, or compressed spatial grids has been altered, validation fails immediately and blocks rendering.
4. Upon passing verification, the script generates and displays the 6-panel ($3 \times 2$) diagnostic figure (`*.verified_snapshot.png`).

---

## Theoretical Framework (Generalized SPHY Operators)

The telemetry dataset captures the deterministic evolution of a continuous complex order parameter $\Psi(\mathbf{r}, t)$ coupled to an effective gravitational-Coriolis curvature potential:

$$\Psi(r, \phi, t) = \rho(r) \exp\left(i \, \Theta_{\mathrm{SPHY}}(r, \phi, t)\right)$$

To protect core intellectual property, internal kernel transformations are encapsulated within the generalized operator $\mathcal{O}_{\mathrm{SPHY}}$ and curvature coupling tensor $\mathcal{G}_{\mathrm{SPHY}}$:

$$\Theta_{\mathrm{SPHY}}(r, \phi, t) = q\phi + \mathcal{F}_{\mathrm{SPHY}}(r) - \omega_0 t + \mathcal{G}_{\mathrm{SPHY}}\left(R_{\mu\nu}, \mathbf{\Omega}_C\right)$$

where:
* $q \in \mathbb{Z}$ is the integer topological winding number;
* $\mathcal{F}_{\mathrm{SPHY}}(r)$ denotes the radial influx potential profile;
* $\mathcal{G}_{\mathrm{SPHY}}(R_{\mu\nu}, \mathbf{\Omega}_C)$ represents the proprietary gravitational-Coriolis phase-locking operator linking local curvature proxies ($R_{\mu\nu}$) to the rotational Coriolis frame ($\mathbf{\Omega}_C$).

The conserved topological circulation invariant along any closed contour $C$ is strictly preserved:

$$\Gamma_C = \oint_{C} \kappa \, \nabla \Theta_{\mathrm{SPHY}} \cdot d\mathbf{l} = 2\pi \kappa q$$

### Deterministic 3-Qubit GHZ Projection & Noise Rejection ($p = 1.0$)
Three entangled qubits ($\mathrm{qb}_{01}, \mathrm{qb}_{02}, \mathrm{qb}_{03}$) in the $|\mathrm{GHZ}\rangle = \frac{1}{\sqrt{2}}(|000\rangle + |111\rangle)$ basis are deterministically projected from the phase manifold:

$$\psi_k(t) = \mathcal{O}_{\mathrm{SPHY}}\left(\Theta_{\mathrm{SPHY}}, \, \frac{2\pi k}{3}, \, \mathcal{C}_0, \, \sigma_0^2\right), \quad k \in \{0, 1, 2\}$$

with coherence locked at $\mathcal{C}_0 = 0.999999$ ($99.9999\%$) and deterministic envelope variance bounded at $\sigma_0^2 = 0.0001$. Under simultaneous maximum external perturbation pressure (**Bit-Flip $p = 1.0$** and **Thermal Noise $p = 1.0$**), topological phase-locking isolates and rejects the noise channels without degrading GHZ parity or Bell--CHSH non-local correlations ($S \approx 2.7423 > 2.0$).

---

## Dataset Schema (`sphy_vortex_telemetry.parquet`)

Each row in the Parquet dataset corresponds to a discrete simulation frame ($t_n = n \cdot \Delta t$) containing scalar physical invariants, quantum state projections, compressed spatial buffers, and cryptographic signatures:

| Category | Columns | Description |
| :--- | :--- | :--- |
| **Chronometry** | `frame`, `time_s`, `atomic_timestamp_ns`, `atomic_timestamp_iso` | Frame index, simulation time, and UTC nanosecond epoch clock |
| **Vortex & Topology** | `winding_q`, `mean_amplitude`, `max_velocity`, `circulation_numerical`, `circulation_theoretical` | Topological winding charge $q$ and conserved circulation $\Gamma_C$ |
| **GHZ Quantum State** | `coherence_index`, `variance_index`, `imposed_phase_rad`, `ghz_fidelity`, `ghz_parity_even`, `qb01..03_state`, `qb01..03_wave`, `qb01..03_prob_one` | Deterministic 3-qubit GHZ wave amplitudes, binary states, and even-parity verification |
| **Noise Rejection ($p=1.0$)** | `bit_flip_p`, `thermal_noise_p`, `thermal_noise_rejected`, `bit_flip_rejected`, `noise_rejection_efficiency` | Telemetry metrics for intercepted external bit-flip and thermal perturbations |
| **Physical Invariants** | `noether_charge`, `er_epr_correlation`, `entropia_shannon`, `tensor_gravitacional_einstein`, `novel_plasma_iter_cern`, `entropia_von_neumann`, `bell_chsh`, `phase_decoherence`, `action_density` | Coupled relativistic, thermodynamic, and quantum information invariants |
| **Sealed Visual Buffers** | `grid_x_b64`, `grid_y_b64`, `field_theta_b64`, `field_rho_b64`, `field_vx_b64`, `field_vy_b64`, `ghz_phase_domain_b64`, `ghz_w1..w3_curve_b64`, `noise_thermal_qb01..03_b64`, `noise_bitflip_qb01..03_b64` | `zlib`-compressed `float32` arrays encoded in Base64 for zero-math visual reconstruction |
| **Cryptographic Chain** | `prev_sha512_hash`, `sha512_hash` | Recursive SHA-512 hash linking frame $n-1$ to frame $n$ |

---

## Cryptographic Integrity Protocol

Every frame $n$ is authenticated using a chained SHA-512 digest computed over the canonical JSON serialization of all telemetry fields and compressed buffers:

$$H_n = \mathrm{SHA\text{-}512}\Big(H_{n-1} \,\|\, \mathrm{CanonicalJSON}(\mathcal{D}_n)\Big), \quad H_0 = \text{\texttt{GENESIS\_SPHY\_GHZ\_SHA512}}$$

`validador_coriolis_parquet.py` independently recomputes $H_n$ across all rows before rendering any visual output, guaranteeing tamper-evident data provenance.

---

## Author

**Deywe Okabe**  
*HARPIA QUANTUM DEEPTECH / BLACK SWAN RESEARCHer*
