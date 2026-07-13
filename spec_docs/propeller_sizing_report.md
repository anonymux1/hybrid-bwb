# Propeller Sizing & Cruise Aerodynamic Optimization (Milestone D)

This document analyzes the propeller sizing, power absorption, and cruise operating point optimization for the Hybrid BWB aircraft (Milestone D sizing), comparing the Baseline (Pure ICE) configuration against the boosted Hybrid (Variant B/C) configurations.

---

## 1. Takeoff Power Absorption & Sizing

The propeller must absorb the maximum shaft power delivered by the powerplant at takeoff:
*   **Baseline (Pure ICE):** Max power $= 250\text{ kW}$ (Mercedes OM656).
*   **Variant B/C (Hybrid Boost):** Max power $= 250\text{ kW}$ (ICE) $+ 50\text{ kW}$ (YASA boost) $= \mathbf{300\text{ kW}}$ shaft power (a **$+20.0\%$ increase**).

Using propeller power coefficient scaling ($C_p = P / (\rho n^3 D^5)$) at takeoff ($2,200\text{ RPM}$, $C_{p\text{TO}} = 0.08$):
*   **Baseline Propeller Diameter ($D_{\text{base}}$):** **$2.20\text{ m}$**
*   **Hybrid Propeller Diameter ($D_{\text{boost}}$):** **$2.28\text{ m}$** (an increase of **$+3.7\%$ / $+8.2\text{ cm}$**)
This slight diameter increase is required to absorb the extra $50\text{ kW}$ mechanical boost from the YASA motor during takeoff.

---

## 2. Cruise Operating Point Trade-Offs

During cruise ($V_{\text{cruise}} = 61.1\text{ m/s}$ at $10,000\text{ ft}$), the power required to drive the propeller is much lower than at takeoff, especially for the HDEP configuration (Variant C) which delegates 25% of its cruise thrust to the distributed EDFs:
*   **Baseline Propeller Cruise Power:** $61.5\text{ kW}$ (direct drive).
*   **Variant C Propeller Cruise Power:** $46.2\text{ kW}$ (ICE direct mechanical portion).

The following table evaluates three cruise operating points for the larger $2.28\text{ m}$ propeller in Variant C against the baseline:

| Parameter | 1. Baseline | 2. Variant C (Constant RPM) | 3. Variant C (Reduced RPM) |
| :--- | :---: | :---: | :---: |
| **Propeller Diameter ($D$)** | $2.20\text{ m}$ | $2.28\text{ m}$ | **$2.28\text{ m}$** |
| **Cruise Shaft Power ($P$)** | $61.5\text{ kW}$ | $46.2\text{ kW}$ | **$46.2\text{ kW}$** |
| **Rotational Speed ($n$)** | $2,000\text{ RPM}$ | $2,000\text{ RPM}$ | **$1,500\text{ RPM}$** |
| **Power Coefficient ($C_p$)** | $0.0355$ | $0.0222$ ($-51.6\%$) | **$0.0526$** (+$182.5\%$) |
| **Advance Ratio ($J$)** | $0.83$ | $0.80$ | **$1.07$** (+$33.8\%$) |
| **Blade Tip Speed ($V_{\text{tip}}$)** | $238.5\text{ m/s}$ | $246.8\text{ m/s}$ | **$189.5\text{ m/s}$** ($-23.2\%$) |
| **Tip Mach Number ($M_{\text{tip}}$)** | $0.726$ | $0.751$ | **$0.577$** |
| **Propulsive Efficiency ($\eta_p$)** | $\sim 82.0\%$ | $\sim 78.0\%$ (Trim penalty) | **$\sim 85.0\% - 87.0\%$** |

---

## 3. Engineering Interpretation & Cruise Strategy

### 3.1 The Danger of Constant RPM Cruise (Option 2)
If Variant C operates the larger $2.28\text{ m}$ propeller at the baseline $2,000\text{ RPM}$ in cruise:
1.  **Blade Underloading:** Absorbing only $46.2\text{ kW}$ forces the variable-pitch governor to twist the blades to a **very low pitch angle** ($\beta$).
2.  **Efficiency Loss:** Operating at flat pitch angles forces the blade profiles to work at very low angles of attack, close to zero lift. This results in poor blade element lift-to-drag ratios, dropping propulsive efficiency to $\eta_p \approx 78\%$.
3.  **Acoustic & Profile Drag Penalty:** Tip Mach remains high ($0.751$), leading to high blade profile drag and increased cabin/external noise.

### 3.2 The Benefit of Reduced RPM Cruise (Option 3 - Selected)
By **reducing the propeller speed to $1,500\text{ RPM}$** during cruise:
1.  **Optimal Blade Loading:** Lowering $n$ raises the power coefficient $C_p$ by **$+182.5\%$** to $0.0526$. To absorb the $46.2\text{ kW}$, the blades must pitch up to a **higher pitch angle** (matching the high advance ratio $J = 1.07$).
2.  **Efficiency Gain:** Operating at higher pitch angles aligns the blade profiles with their optimal lift-to-drag angle of attack. Propulsive efficiency increases to **$85\% - 87\%$**, directly saving fuel.
3.  **Profile Power Savings:** Propeller blade profile drag scales with tip speed cubed ($V_{\text{tip}}^3$). Dropping the tip speed from $246.8\text{ m/s}$ to $189.5\text{ m/s}$ reduces blade profile drag power losses by **$55.0\%$**!
4.  **Acoustic Footprint Reduction:** Tip Mach drops from $0.751$ to a quiet **$0.577$**, reducing propeller noise by **$6 - 8\text{ dB}$**.

### 3.3 Propulsion Control Logic for the FCS
The variable-pitch propeller governor must be integrated with the electronic engine control unit (ECU):
*   **Takeoff:** Command $2,200\text{ RPM}$ and automatic pitch governing to absorb the full $300\text{ kW}$ (ICE + YASA boost).
*   **Cruise:** Transition to **$1,500\text{ RPM}$** and command the propeller governor to maintain optimal pitch angles ($\beta \approx 25^\circ - 30^\circ$) to maximize cruise propulsive efficiency.
