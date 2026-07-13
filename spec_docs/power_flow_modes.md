# Hybrid Power Flow Sizing & Regeneration Modes

This document establishes the detailed power flow modes, electrical load splits, and energy regeneration capabilities for the Hybrid Blended Wing Body (BWB) aircraft (Milestone D sizing). It details the series-parallel integration of the Mercedes OM656 Internal Combustion Engine (ICE), the central YASA-class yokeless axial-flux motor/generator, the distributed trailing-edge Electric Ducted Fans (EDFs), and the lithium-ion buffer battery.

---

## 1. Summary of Power Flow Parameters (Milestone D)

| System Component | Parameter | Value | Unit | Efficiency ($\eta$) |
| :--- | :--- | :---: | :---: | :---: |
| **ICE (Mercedes OM656)** | Max Power Output | $250.0$ | $\text{kW}$ | — |
| **YASA Axial Flux Motor/Gen** | Max Power Output | $80.0$ | $\text{kW}$ | $95.0\%$ (Motor / Gen) |
| **Distributed EDFs (6 Fans)** | Max Electrical Input | $30.0$ | $\text{kW}$ | $90.0\%$ (Motor) $\times$ $70.0\%$ (Fan) |
| **Battery Pack (Lithium-ion)** | Capacity | $15.4$ | $\text{kWh}$ | $98.0\%$ (Discharge / Charge) |
| **Electrical Cable Transmission** | Transmission Efficiency | — | — | $98.0\%$ |

---

## 2. Power Flow Modes

### Mode 1: Takeoff (Double-Boost Mode)
*   **Concept:** To maximize takeoff thrust and lift, the aircraft utilizes a dual mechanical and electrical power boost. 
*   **ICE Power:** The central OM656 diesel engine operates at max power: **$250.0\text{ kW}$**.
*   **YASA Mechanical Boost:** The axial-flux motor acts as a motor, drawing power from the battery to provide an additional **$+50.0\text{ kW}$** directly to the main pusher propeller shaft.
    *   *Total Propeller Shaft Power:* $250.0 + 50.0 = \mathbf{300.0\text{ kW}}$.
    *   *Pusher Propeller Thrust Power ($\eta_{\text{prop}} = 70\%$ at takeoff):* **$210.0\text{ kW}$**.
*   **EDF Electrical Boost:** The battery simultaneously powers the 6 distributed trailing-edge EDFs at a total electrical input of **$30.0\text{ kW}$**.
    *   *EDF Thrust Power ($\eta_{\text{motor\_fan}} = 63\%$, $\eta_{\text{cable}} = 98\%$):* **$18.5\text{ kW}$** (powering the OTW/USB blown flaps to increase $C_{L\text{max}}$ to $2.2$).
*   **Total Thrust Power Delivered:** $210.0 + 18.5 = \mathbf{228.5\text{ kW}}$ equivalent.
*   **Battery Discharge Profile:**
    *   *YASA motor draw:* $50.0 / 0.95 = 52.6\text{ kW}$.
    *   *EDF draw:* $30.0 / 0.98 = 30.6\text{ kW}$ (direct battery output).
    *   *Total Battery Discharge Power:* **$82.6\text{ kW}$**.
    *   *Max Boost Duration:* With a $15.4\text{ kWh}$ battery, this double-boost can be sustained for **$11.2\text{ minutes}$**, which is more than double the standard 5-minute takeoff/climb window.

### Mode 2: Cruise (Generation & BLI Mode)
*   **Concept:** The central propeller generates the majority of cruise thrust directly, avoiding conversion losses. The central axial-flux motor acts as a generator, drawing power from the ICE to run the EDFs at low power to ingest the boundary layer (BLI) and trickle-charge the battery.
*   **Cruise Thrust Required:** $825.9\text{ N}$ at $V_{\text{cruise}} = 61.1\text{ m/s}$ ($50.5\text{ kW}$ thrust power required).
*   **Pusher Propeller Shaft Power:** Generates $75\%$ of cruise thrust ($619.4\text{ N}$).
    *   *Propeller Shaft Power ($\eta_{\text{prop}} = 82\%$):* **$46.2\text{ kW}$** (direct mechanical drive).
*   **EDF Electrical Input:** Generates $25\%$ of cruise thrust ($206.5\text{ N}$) for BLI wake-filling.
    *   *EDF Electrical Input Required:* **$20.4\text{ kW}$** total.
*   **Battery Charge:** Trickle charge at **$5.0\text{ kW}$**.
*   **Generator Load:**
    *   *Total Generator Electrical Output:* $20.4 + 5.0 = 25.4\text{ kW}$.
    *   *YASA Generator Shaft Load ($\eta_{\text{gen}} = 95\%$):* **$26.8\text{ kW}$** drawn from the ICE crankshaft.
*   **Total ICE Crankshaft Power:** $46.2\text{ kW} + 26.8\text{ kW} = \mathbf{72.9\text{ kW}}$ (representing a highly fuel-efficient **$29.2\%$ partial load** on the Mercedes OM656).

### Mode 3: Descent (Regeneration Mode)
*   **Concept:** During glide descent from $10,000\text{ ft}$ (Rate of Descent $RoD = 3.0\text{ m/s}$), potential energy is harvested to recharge the battery. The ICE is throttled back to idle or shut down.
*   **Potential Energy Release Rate:**
    $$P_{\text{pot}} = \frac{MTOW \cdot g \cdot RoD}{1000} = \frac{1,796.5 \cdot 9.81 \cdot 3.0}{1000} = \mathbf{52.9\text{ kW}}$$
*   **Windmilling Pusher Propeller:** The airflow spins the $2.1\text{ m}$ propeller. The YASA unit acts as a generator, drawing torque from the windmilling shaft.
    *   *Propeller Windmilling Shaft Power ($\eta_{\text{windmill}} = 40\%$):* **$21.1\text{ kW}$**.
    *   *YASA Generator Electrical Output:* **$20.1\text{ kW}$** sent to the battery.
*   **Windmilling EDFs:** The airflow through the inboard ducts spins the 6 ducted fans. The EDF motors act as generators.
    *   *EDF Windmilling Mechanical Power:* **$5.0\text{ kW}$** (total captured across 6 ducts).
    *   *EDF Generator Electrical Output ($\eta_{\text{motor}} = 90\%$, $\eta_{\text{cable}} = 98\%$):* **$4.4\text{ kW}$** sent to the battery.
*   **Total Battery Charging Power:** $20.1 + 4.4 = \mathbf{24.5\text{ kW}}$.
*   **Energy Recovered:** Over a standard 15-minute glide descent:
    $$\text{Energy Recovered} = 24.5\text{ kW} \cdot 0.25\text{ hours} = \mathbf{6.13\text{ kWh}}$$
    This recovers **$39.8\%$ of the battery's total capacity** ($15.4\text{ kWh}$), preparing the pack for landing flare, taxiing, or a potential go-around without burning fuel.

---

## 3. Flight Control System (FCS) Power Management Guidelines

1.  **FCS State Machine:** The power management system must feature a high-reliability state machine with 3 primary states corresponding to the flight phases: Takeoff (Double-Boost), Cruise (Generation & BLI), and Descent (Regen).
2.  **State Transitions:**
    *   *Takeoff to Cruise:* Triggered by climbing past transition altitude or throttling back from $100\%$ to cruise throttle. The YASA unit seamlessly transitions from motoring (pulling $52.6\text{ kW}$ from the battery) to generating (sending $25.4\text{ kW}$ to the bus).
    *   *Cruise to Descent:* Triggered by reducing throttle below cruise drag requirements. The ICE retards to idle, and the YASA generator reverses torque to capture windmilling energy.
3.  **Battery Thermal Management:** During regeneration at $24.5\text{ kW}$ ($1.6\text{C}$ charge rate) and takeoff discharge at $82.6\text{ kW}$ ($5.4\text{C}$ discharge rate), liquid cooling channels in the BHAVAR carbon battery bay must actively manage temperature.
