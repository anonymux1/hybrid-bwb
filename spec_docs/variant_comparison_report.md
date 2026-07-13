# Configuration Trade Study & Cruise Altitude Review (Milestone D - Propeller Optimized)

This document provides a comprehensive trade study comparing three design configurations for the Hybrid BWB aircraft (Milestone D sizing: $400\text{ kg}$ payload, $450\text{ kg}$ fuel) to evaluate whether the hybrid distributed propulsion system is worth its weight penalty. It includes the optimized propeller cruise aerodynamics (Option B: reduced 1,500 RPM cruise).

---

## 1. Quantitative Sizing Comparison (Propeller-Optimized)

The following table compares the three design configurations in absolute and percentage terms, using the **Baseline (Pure ICE)** configuration as the reference ($0\%$):

*   **Baseline (Pure ICE):** No EDFs, no central axial motor, no battery. Direct mechanical pusher propeller drive.
*   **Variant B (Hybrid Pusher):** Integrated YASA axial motor/generator and battery, but no distributed EDFs. Includes the optimized $2.28\text{ m}$ propeller running at $1,500\text{ RPM}$ in cruise ($\eta_p = 86\%$).
*   **Variant C (Full HDEP):** Integrated YASA motor/generator, battery, and 6 distributed trailing-edge EDFs. Includes the optimized $2.28\text{ m}$ propeller running at $1,500\text{ RPM}$ in cruise ($\eta_p = 86\%$).

| Sizing Parameter | Baseline (Pure ICE) | Variant B (Hybrid Prop) | Variant C (HDEP Blown Flaps) |
| :--- | :---: | :---: | :---: |
| **Operating Empty Weight (OEW)** | $780.9\text{ kg}$ | $906.5\text{ kg}$ (**$+16.1\%$**) | $946.5\text{ kg}$ (**$+21.2\%$**) |
| **Maximum Takeoff Weight (MTOW)** | $1,630.9\text{ kg}$ | $1,756.5\text{ kg}$ (**$+7.7\%$**) | $1,796.5\text{ kg}$ (**$+10.2\%$**) |
| **Takeoff Lift Coefficient ($C_{L\text{max}}$)** | $1.30$ | $1.30$ ($0.0\%$) | $2.20$ (**$+69.2\%$**) |
| **Takeoff Speed ($V_{\text{TO}}$)** | $99.0\text{ km/h}$ | $102.8\text{ km/h}$ (**$+3.8\%$**) | $79.9\text{ km/h}$ (**$-19.3\%$**) |
| **Takeoff Ground Roll** | $229.6\text{ m}$ | $207.8\text{ m}$ (**$-9.5\%$**) | $114.5\text{ m}$ (**$-50.1\%$**) |
| **Landing Speed** | $85.9\text{ km/h}$ | $90.2\text{ km/h}$ (**$+5.0\%$**) | $73.8\text{ km/h}$ (**$-14.1\%$**) |
| **Landing Ground Roll** | $82.9\text{ m}$ | $91.3\text{ m}$ (**$+10.2\%$**) | $61.1\text{ m}$ (**$-26.2\%$**) |
| **Cruise Fuel Flow Rate** | $12.90\text{ kg/h}$ | $13.25\text{ kg/h}$ (**$+2.7\%$**) | $13.76\text{ kg/h}$ (**$+6.6\%$**) |
| **Cruise Flight Range** | **$7,671.7\text{ km}$** | **$7,470.6\text{ km}$** (**$-2.6\%$**) | **$7,193.8\text{ km}$** (**$-6.2\%$**) |

---

## 2. Aerodynamic & Operational Impact Analysis

### 2.1 Impact of Propeller RPM Cruise Optimization
By sizing the propeller to absorb $300\text{ kW}$ at takeoff, the diameter increases from $2.20\text{ m}$ to $2.28\text{ m}$.
*   **The Power Coefficient Problem:** Cruising with a larger propeller at low power ($46.2\text{ kW}$ for Variant C) at the standard $2,000\text{ RPM}$ drops $C_p$ by $-51.6\%$, forcing the blades to flat pitch and reducing efficiency ($\eta_p \approx 78\%$).
*   **The RPM Reduction Solution (Selected):** Cruising at **$1,500\text{ RPM}$** increases the advance ratio to $J = 1.07$ and $C_p$ to $0.0526$. This forces the variable-pitch governor to twist the blades to their optimal aerodynamic pitch angle ($\beta \approx 25^\circ - 30^\circ$).
*   **Net Sizing Benefits:**
    1.  **Efficiency:** Propeller efficiency in cruise rises from $82\%$ to **$86\%$**.
    2.  **Variant B Range Recovery:** The range penalty drops from $-7.2\%$ to only **$-2.6\%$** (recovering $347\text{ km}$ of range).
    3.  **Variant C Range Recovery:** The range penalty drops from $-9.2\%$ to only **$-6.2\%$** (recovering $230\text{ km}$ of range).
    4.  **Acoustics & Drag:** Blade tip Mach drops to $0.577$ (reducing noise by $6-8\text{ dB}$) and blade profile drag losses drop by **$55\%$**.

### 2.2 Is the HDEP System (Variant C) Worth the Weight Penalty?
**Yes.** Symmetrically running the HDEP system at takeoff cuts ground roll in half (**$114.5\text{ m}$** vs **$229.6\text{ m}$**), and provides active yaw damping and emergency glide-slope extension. The propeller RPM cruise optimization ensures that this substantial operational capability is bought at a very small cruise range cost (**$-6.2\%$**).

---

## 3. Cruise Altitude Review (Milestone C onwards)

For the full-scale unmanned vehicles (Milestones C, D, and E) powered by turbocharged aviation-converted diesel engines:

### 3.1 Optimal Cruise Altitude Range: 10,000 ft to 15,000 ft (3,048 m to 4,572 m)
This altitude band represents the thermodynamic and aerodynamic "sweet spot" for our HDEP airframe:

1.  **Engine Manifold Pressure Maintenance:** The Mercedes OM654 M (Milestone C) and OM656 (Milestone D) utilize advanced two-stage turbochargers. These systems can maintain sea-level manifold pressure (yielding $100\%$ crankshaft power) up to a critical altitude of approximately **$12,000\text{ ft} - 15,000\text{ ft}$**. Cruising within this band maximizes true airspeed (TAS) for a given fuel flow because the air density is lower, reducing profile drag.
2.  **EDF Density Limitations:** Small-diameter distributed EDFs are highly sensitive to air density. At altitudes above $15,000\text{ ft}$, the low air density causes a significant drop in EDF thrust for a given electrical power draw, reducing their effectiveness for active yaw damping and BLI.
3.  **Propeller Aerodynamic Limits:** At altitudes above $15,000\text{ ft}$, variable-pitch propeller blades must operate at high pitch angles to absorb engine torque. This can cause blade cavitation or compressibility drag losses at the tips.
4.  **Service Ceiling:** While the certified service ceiling of these engines is higher (e.g. $25,000\text{ ft}$ for the RED A03 V12 in Milestone E), the HDEP airframe should limit cruise to **$12,000\text{ ft} - 18,000\text{ ft}$** to maintain sufficient EDF control authority.
