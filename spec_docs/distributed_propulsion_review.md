# Distributed Propulsion & Blown Flap Aero-Propulsive Trade Study

This document evaluates the aerodynamic, structural, and performance trade-offs of the proposed **Hybrid Distributed Propulsion (HDEP)** architecture for the Milestone D BWB aircraft, placing 4–6 Electric Ducted Fans (EDFs) along the trailing edge (TE) of the inboard wing section to blow directly over the inboard flaps.

---

## 1. Propulsion Configurations Evaluated

We compare two configurations to evaluate the net benefit of the hybrid distributed architecture:

1.  **Pure ICE Pusher (Direct Mechanical Drive):**
    *   *Propulsion:* Centerline Mercedes OM656 driving a $2.1\text{ m}$ variable-pitch pusher propeller directly ($\eta_p = 82\%$).
    *   *Controls:* No EDFs, no battery, no generator. Saves $165.6\text{ kg}$ of empty weight. Yaw controlled purely via wingtip clamshell drag rudders.
2.  **Hybrid Distributed Propulsion (HDEP + Blown Flaps):**
    *   *Propulsion:* OM656 direct mechanical drive ($75\%$ cruise thrust) + $80\text{ kW}$ generator powering 6 distributed $120\text{ mm}$ EDFs along the inboard trailing edge ($25\%$ cruise thrust) + $15.4\text{ kWh}$ buffer battery.
    *   *Aero-Propulsive Coupling:* Over-the-Wing Blowing (OTW) / Upper Surface Blowing (USB) over the inboard flap, utilizing the Coandă effect to generate supercirculation lift. Boundary Layer Ingestion (BLI) reduces profile drag, increasing L/D by $10\%$.

---

## 2. Quantitative Performance Comparison

The following table summarizes the performance metrics calculated in our trade studies (refer to scripts [distributed_propulsion_trade.py](file:///F:/3D/Analyses/Hybrid%20BWB/scripts/distributed_propulsion_trade.py) and [takeoff_comparison.py](file:///F:/3D/Analyses/Hybrid%20BWB/scripts/takeoff_comparison.py)):

| Performance Parameter | Pure ICE Pusher | Hybrid Distributed (HDEP) | Net Delta |
| :--- | :---: | :---: | :---: |
| **Maximum Takeoff Weight (MTOW)** | $1,630.9\text{ kg}$ | $1,796.5\text{ kg}$ | $+165.6\text{ kg}$ ($+10.2\%$) |
| **Cruise Aerodynamic Efficiency ($L/D$)** | $19.4$ | $21.34$ (With $10\%$ BLI benefit) | $+1.94$ ($+10.0\%$) |
| **Cruise Propulsive Efficiency** | $82.0\%$ (Direct) | $76.2\%$ (Weighted path average\*) | $-5.8\%$ |
| **Required Cruise Thrust** | $824.7\text{ N}$ | $825.9\text{ N}$ | $+1.2\text{ N}$ ($+0.1\%$) |
| **Total Cruise Shaft Power Required** | $61.5\text{ kW}$ | $67.7\text{ kW}$ | $+6.2\text{ kW}$ ($+10.1\%$) |
| **Takeoff Lift Coefficient ($C_{L\text{max}}$)** | $1.30$ | $2.20$ (Blown Flaps Active) | $+0.90$ ($+69.2\%$) |
| **Takeoff Stall Speed ($V_{\text{stall}}$)** | $25.0\text{ m/s}$ ($90.0\text{ km/h}$) | $20.2\text{ m/s}$ ($72.6\text{ km/h}$) | $-4.8\text{ m/s}$ ($-19.2\%$) |
| **Takeoff Speed ($1.1 \cdot V_{\text{stall}}$)** | $27.5\text{ m/s}$ ($99.0\text{ km/h}$) | $22.2\text{ m/s}$ ($79.9\text{ km/h}$) | $-5.3\text{ m/s}$ ($-19.3\%$) |
| **Average Takeoff Thrust** | $3,200\text{ N}$ | $4,600\text{ N}$ (ICE + Electric Boost) | $+1,400\text{ N}$ ($+43.8\%$) |
| **Takeoff Ground Roll Distance** | **$229.6\text{ m}$** | **$114.5\text{ m}$** | **$-115.1\text{ m}$ ($-50.1\%$)** |
| **Cruise Fuel Flow Rate** | $12.90\text{ kg/h}$ | $14.21\text{ kg/h}$ | $+1.31\text{ kg/h}$ ($+10.2\%$) |
| **Cruise Flight Range** | **$7,671.7\text{ km}$** | **$6,965.6\text{ km}$** | **$-706.1\text{ km}$ ($-9.20\%$)** |

*\*Note: The hybrid cruise path is split $75\%$ direct mechanical ($\eta = 82\%$) and $25\%$ electrical ($\eta = 58.6\%$, accounting for generator, transmission, motor, and small-fan losses).*

---

## 3. Engineering Analysis of the Trailing-Edge EDF Placement

Placing the row of distributed EDFs along the trailing edge of the inboard wing (inboard of the kink, spanwise $y \approx 1.0\text{ m}$ to $2.0\text{ m}$) yields several distinct aerodynamic and mechanical behaviors:

### 3.1 Upper Surface Blowing (USB) & Blown Flap Lift Augmentation
*   **Coandă Effect Supercirculation:** Deflecting the inboard flaps (located directly behind the EDF exhausts) downward forces the high-velocity jet to follow the flap curvature. This turns the thrust vector downward and increases the circulation lift across the entire inboard wing, raising $C_{L\text{max}}$ to **$2.2$**.
*   **Takeoff Distance Reduction:** Despite a $165.6\text{ kg}$ weight penalty, the hybrid system reduces takeoff speed by **$19.3\%$** and cuts the required takeoff ground roll in half (**$114.5\text{ m}$** vs **$229.6\text{ m}$**). This enables operation from short, undeveloped runways.
*   **Auxiliary Pitch Control:** The high-velocity jet blowing over the inboard flaps increases their dynamic pressure, giving them exceptional pitching moment authority to counter thrust-induced pitching moments.

### 3.2 Yaw Control Authority Sizing
By moving the distributed EDFs from the centerline roof to the inboard wing section, the lateral offset ($y_{\text{EDF}}$) increases from $0.8\text{ m}$ to **$1.6\text{ m}$** (centroid of the EDF group on each side).

*   **Max Differential Thrust ($T_{\text{edf\_diff}}$):** $450\text{ N}$ (one side at 100% thrust, i.e., 3 fans at $150\text{ N}$, other side at 0%).
*   **Max Yaw Moment ($N_{\text{edf}}$):**
    $$N_{\text{edf}} = T_{\text{edf\_diff}} \cdot y_{\text{EDF}} = 450\text{ N} \cdot 1.6\text{ m} = \mathbf{720.0\text{ N}\cdot\text{m}}$$
*   **Yaw Authority Comparison:**
    *   Moving the EDFs to the inboard wing increases their yaw authority by **$50.0\%$** ($720\text{ N}\cdot\text{m}$ vs $480\text{ N}\cdot\text{m}$).
    *   However, this remains insufficient to handle the $10^\circ$ sideslip gust restoring moment (**$5,631.8\text{ N}\cdot\text{m}$**).
    *   **Conclusion:** Differential EDF thrust is highly effective for active Dutch Roll damping and fine yaw trim during cruise, but **cannot act as the sole yaw control system**. The wingtip clamshell drag rudders remain mandatory for high-sideslip trimming (crosswinds).

---

## 4. Final Design Recommendations & Operational Strategy

To maximize the benefits of the HDEP architecture while avoiding its range penalties, we recommend the following design and operational guidelines:

1.  **HDEP is Worth Pursuing:** The massive $50.1\%$ reduction in takeoff distance and the safety benefits of electric-only redundancy make HDEP highly worth pursuing for a low-cost, short-takeoff-and-landing (STOL) utility platform.
2.  **Cruise Thrust Management (Range Optimization):**
    *   Running the electrical EDF path in cruise is highly inefficient (conversion losses yield $58.6\%$ efficiency vs $82\%$ for direct drive).
    *   *Cruise Strategy:* Throttle back the EDFs to a low power setting (just enough for boundary layer ingestion wake-filling to offset their own profile drag, using approximately $5-10\text{ kW}$) or shut them down completely.
    *   All primary cruise thrust must be generated by the central ICE pusher propeller.
3.  **Active Dutch Roll Damper:** Configure the FCS to use high-bandwidth differential EDF thrust for active yaw rate damping during cruise, minimizing the drag penalties associated with opening the mechanical clamshell drag rudders.
4.  **Structural Spar Integration:** The inboard wing section is structurally deep ($18\%$ thickness at Station 2), providing ample space for the EDF inlet ducting, motor mounts, and high-voltage power cables without compromising the structural integrity of the triple-spar wing box.
