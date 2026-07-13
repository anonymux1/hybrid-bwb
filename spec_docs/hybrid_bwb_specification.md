# Hybrid Blended Wing Body (BWB) Aircraft Design Specification (v2.2)

This document establishes the technical baseline, design specifications, and staged development pathway for the proposed **Hybrid-Electric Blended Wing Body (BWB) aircraft**. It details a BWB-inspired, tailless airframe with a thick lifting body fuselage and a high-mounted rear pusher prop, utilizing the specialized **BHAVAR composite molding process** from Milestone B onwards.

---

## 1. Executive Summary & Sizing Strategy

The design combines the high aerodynamic efficiency of a tailless BWB-inspired lifting fuselage with a **series-parallel hybrid-electric propulsion system (HEPS)**. 
To mitigate financial, control-law, and structural risks, the project scales up methodically across six distinct developmental milestones, utilizing a **staged propulsion strategy** (transitioning from pure electric pusher at subscale, to parallel hybrid pusher in Milestone C, to full HDEP with I4, I6, and V12 engines in Milestones D, E, and F):

```mermaid
graph TD
    M_A["Milestone A: Subscale Electric Pusher Only<br>(Ender 3 ABS, COTS, ~500g)"] -->|Validate Control Laws & Mixer| M_B
    M_B["Milestone B: Medium Electric Pusher Only<br>(BHAVAR Carbon, ~2.5m span)"] -->|Validate Structures & Flutter| M_C
    M_C["Milestone C: Hybrid Pusher - Variant B<br>(Stripped I4 OM654 + YASA, 1156kg MTOW)"] -->|Validate Hybrid Powertrain & Regen| M_D
    M_D["Milestone D: I4 HDEP - Variant C<br>(Stripped I4 OM654 + YASA + EDFs, 1156kg MTOW)"] -->|Validate Blown Flaps & BLI| M_E
    M_E["Milestone E: I6 HDEP - Variant C<br>(Stripped I6 OM656 + YASA + EDFs, 1797kg MTOW)"] -->|Scale Power & Payload| M_F
    M_F["Milestone F: V12 HDEP - Variant C<br>(RED V12 + YASA + EDFs, 3398kg MTOW)"] -->|Maximize Range & Payload| Fly["Operational Deployment"]
```

### Staged Development Strategy:
*   **Milestone A (Subscale, ~1.0m span, ~500g):** Pure electric pusher (no EDFs). Sized to validate core flight dynamics (Duck Tail pitch trim, clamshell yaw control, roll-yaw mixer, and autopilot PID loops) with minimum complexity.
*   **Milestone B (Medium, ~2.5m span, ~10kg):** Pure electric pusher (no EDFs). Sized to validate BHAVAR composite molding, triple-spar wing box stiffness, and kink-junction aeroelasticity/flutter.
*   **Milestone C (Full-Scale I4 Hybrid, 1,156kg MTOW):** Built as **Variant B (Hybrid Pusher Only)**. Integrates the stripped I4 Mercedes OM654, YASA motor/generator, and battery on the pusher shaft to validate parallel hybrid power flows, electrical boost, vibration isolation, and energy regeneration, but uses no EDFs (simplifying ducting/wiring).
*   **Milestone D (Full-Scale I4 HDEP, 1,156kg MTOW):** Built as **Variant C (Full HDEP)**. Integrates the trailing-edge EDF row for OTW/USB blown flaps and active Dutch Roll damping, once the core hybrid powertrain is validated in Milestone C.
*   **Milestone E (Full-Scale I6 HDEP, 1,797kg MTOW):** Built as **Variant C (Full HDEP)**. Migrates to the stripped I6 Mercedes OM656, scaling up the airframe, structural frame, and payload capacity to $400\text{ kg}$.
*   **Milestone F (Full-Scale V12 HDEP, 3,398kg MTOW):** Built as **Variant C (Full HDEP)**. Migrates to the RED A03 V12 engine for maximum payload ($800\text{ kg}$) and range capacity.

---

## 2. Airframe Architecture & Aerodynamic Sizing

The airframe is a BWB-inspired design that eliminates horizontal and vertical tails, instead blending the wings and a thick, lifting-body fuselage into a single continuous lifting surface.

```
                      Top View (Half-Model)
                    ========================= Centerline
                   /            |
                  /    Root     |  Bulbous Nose
                 /              \
                /   Inboard LE   \ Sweeps Out (Sweep: 45°)
    ___________/  (Aggressive)    \
   /                  |            \
  /    Outboard LE    |   Kink      \
 /     (Sweep: 28°)   |   Section    \
/                     |               \
\_____________________|_______________/ Trailing Edge
        Outboard TE         Inboard TE
        (3 Flaps)         (Inboard Flap + Duck Tail)
```

### 2.1 Geometric Planform
*   **Wingspan ($b$):** $16.2\text{ m}$
*   **Reference Area ($S_{\text{ref}}$):** $32.4\text{ m}^2$
*   **Aspect Ratio ($AR$):** $8.1$
*   **Root Chord ($c_{\text{root}}$):** $4.2\text{ m}$ (Central Cabin Section)
*   **Tip Chord ($c_{\text{tip}}$):** $0.8\text{ m}$
*   **Mean Aerodynamic Chord (MAC or $\bar{c}$):** $2.35\text{ m}$
*   **Taper Ratio ($\lambda$):** $\approx 0.19$
*   **Sweep Profile:**
    *   *Inboard Leading Edge (LE):* Aggressively sweeps back ($45^\circ$) to blend the thick cabin volume into the wing structure.
    *   *Inboard Trailing Edge (TE):* Milder sweep forward, blending smoothly into the central trailing-edge controls.
    *   *Outboard Wing LE:* Transitions to a $28^\circ$ sweep to optimize outer wing lift-to-drag and structural thickness.
*   **Bell Curve Cross-Sections:**
    *   *Lower Surface:* The lower surface of the wing and the fuselage floor form a very shallow inverted bell curve (cross-section) to maximize usable interior cabin floor space and simplify structural spars.
    *   *Upper Surface:* The upper surface forms a much steeper, bulbous bell curve shape to provide cabin headroom, engine bay clearance, and structural spar depth.
*   **Canted Winglets:** Sized at the wingtips, pointing upward and outward at a **$30^\circ$ cant angle** relative to the horizontal plane. These act as lifting wing extensions (preserving $86.6\%$ of their lift vertically) and provide a passive $C_{n\beta}$ weathercock stability contribution of $0.00849\text{ rad}^{-1}$. Each winglet incorporates a **clamshell (split-flap) control surface** ($A = 0.44\text{ m}^2$) that can be opened asymmetrically to generate pure, decoupled drag for yaw control (decoupled from roll), or deflected symmetrically as auxiliary elevons for pitch/roll control.

### 2.2 Airfoil Selection by Station
To ensure longitudinal trim, high cruise lift-to-drag, and stall safety, the wing coordinates are partitioned into four distinct airfoil stations:

1.  **Station 1: Fuselage / Centerbody (Centerline)**
    *   *Airfoil Profile:* **Modified MH 91** or **NACA 4424 (Modified)**.
    *   *Thickness:* $20\% - 24\%$ thickness-to-chord ratio.
    *   *Design Rationale:* High upper-surface camber (steep bell curve) provides the required volume for the 4-passenger cabin, battery packs, and centerline engine. The lower surface is nearly flat longitudinally. The trailing edge is reflexed to generate a positive pitching moment ($C_{m0} > 0$) to balance a stable, forward center of gravity.
2.  **Station 2: Inboard Wing Section (Large Chord, Swept)**
    *   *Airfoil Profile:* **Reflexed TL 54 (Modified)**.
    *   *Thickness:* $15\% - 18\%$ thickness-to-chord ratio.
    *   *Design Rationale:* Transitions the thick fuselage into the kink. Provides structural depth for the main carbon fiber fuel tanks. The reflexed camber maintains pitch trim authority.
3.  **Station 3: Kink Section (Junction)**
    *   *Airfoil Profile:* **NACA 65,3-013** or **NACA sc0012 (Symmetrical Supercritical)**.
    *   *Thickness:* $12\% - 13\%$ thickness-to-chord ratio.
    *   *Design Rationale:* Resolves the complex three-dimensional flow at the junction between the swept inboard wing and the high-aspect-ratio outboard wing. Symmetrical or supercritical shapes prevent premature shock waves and boundary layer separation in cruise.
4.  **Station 4: Outboard Wing Section (Slim, High-Aspect-Ratio)**
    *   *Airfoil Profile:* **NACA 2412** or **FX 63-137** (transitioning to **MH 60** at the wingtips).
    *   *Thickness:* $10\% - 12\%$ thickness-to-chord ratio.
    *   *Design Rationale:* Maximizes lift-to-drag ratio ($L/D$) in cruise. Sized with a linear washout (twist) of $-3.0^\circ$ at the tip (using the reflexed MH 60 profile) to ensure the wingtips stall last, maintaining roll/yaw control during high angles of attack and preventing tip-stall-induced pitch-up.

---

## 3. Propulsion System & Aft Body Integration

The propulsion system uses a series-parallel hybrid layout. The central Mercedes Internal Combustion Engine (ICE) is coupled directly to a yokeless axial-flux motor/generator (YASA-class) via a reduction gearbox on the main pusher propeller shaft.
*   **Takeoff Mode (Double-Boost):** The ICE runs at max power ($250\text{ kW}$), while the axial motor draws power from the battery to provide a mechanical boost ($+50\text{ kW}$) directly to the $2.1\text{ m}$ variable-pitch pusher propeller. Simultaneously, the battery powers the 6 distributed trailing-edge EDFs ($30\text{ kW}$ total) to activate the OTW/USB blown flaps.
*   **Cruise Mode (Generation & BLI):** The ICE runs at partial load ($72.9\text{ kW}$). The axial motor acts as a generator, drawing $26.8\text{ kW}$ from the engine to power the distributed EDFs ($20.4\text{ kW}$ for BLI) and trickle-charge the battery ($5.0\text{ kW}$), leaving $46.2\text{ kW}$ of direct mechanical shaft power for the pusher propeller.
*   **Descent Mode (Regeneration):** The ICE is throttled back. Both the windmilling propeller (driving the axial generator, yielding $20.1\text{ kW}$) and the windmilling distributed EDFs (yielding $4.4\text{ kW}$) act as generators to recharge the battery at a rate of $24.5\text{ kW}$ (recharging $39.8\%$ of battery capacity in a 15-minute descent).

```
                         Side View (Aft Body)
                         
             High-Mounted Hub --[O]=====> Pusher Propeller
             Tapered Fuselage  / | \ (Rotor Disk entirely above Duck Tail)
             Roofline --->    /__|__\
                            ============= Movable Duck Tail (Aligns with wings)
```

### 3.1 Aft Body & Propeller Integration
*   **Pusher Propeller Mount:** The centerline Mercedes engine drives a 3-blade variable-pitch $2.1\text{ m}$ propeller. The propeller hub is mounted high, positioned close to the tapering roofline of the aft fuselage.
*   **Movable Duck Tail:** A movable central trailing-edge surface, designated as the **Duck Tail**, is positioned directly beneath the propeller rotor disk on the aft centerline. The entire propeller disk area is located above the upper surface of this Duck Tail.
*   **Aero-Propulsive Blending:** In cruise, the Duck Tail aligns with the chord line of the wings. The trailing edge of the Duck Tail and the trailing edge of the inboard wings (incorporating the inboard flaps) blend together into a single, continuous line.
*   **Pitch Trim Control:** The Duck Tail serves as a primary pitch control surface. By deflecting it dynamically, the flight control system can react the pitching moments generated by the high-thrust pusher prop during transitions and high-power climb phases.

### 3.2 Distributed EDF Array & Blown-Flap Integration
An array of 4 to 6 electric ducted fans (EDFs) is embedded along the trailing edge (TE) of the inboard wing section, inboard of the kink region.
*   **Configuration Baseline (6-EDF Setup):** Six $120\text{ mm}$ class ducted fans ($15\text{ kW}$ continuous / $25\text{ kW}$ peak each, providing $150\text{ N}$ peak thrust each), split into left and right groups of 3.
*   **Blown-Flap Interaction (USB):** The EDF row blows directly over the upper surface of the inboard trailing-edge flaps. Deflecting the flaps downward bends the high-velocity exhaust jet (Coandă effect), generating supercirculation lift that increases $C_{L\text{max}}$ from $1.3$ to $2.2$ and cuts takeoff ground roll by $50.1\%$ ($114.5\text{ m}$).
*   **Power Management (Cruise Range Optimization):** To avoid electrical path conversion losses, the EDFs are throttled back to a low power setting (5–10 kW, just enough for boundary layer ingestion wake-filling to offset profile drag) during cruise. All primary cruise thrust is generated by the central ICE pusher prop.
*   **Active Yaw Damping:** While insufficient to counter large yaw disturbances (providing $720\text{ N}\cdot\text{m}$ of yaw moment, compared to the $5,631.8\text{ N}\cdot\text{m}$ required for a $10^\circ$ sideslip gust), differential thrust modulation between the left and right groups is used for high-bandwidth active Dutch Roll damping and fine yaw trimming in cruise.

---

## 4. Staged Development Milestones (A to E)

Comparative sizing and performance metrics across the three full-scale unmanned milestones (C, D, and E), calculated using a BWB aspect ratio of 8.1, cruise speed of $220\text{ km/h}$ at $10,000\text{ ft}$, aerodynamic efficiency $L/D = 19.4$, and propeller efficiency $\eta_p = 0.82$:

| Parameter | Milestone C (OM654 M) | Milestone D (OM656) | Milestone E (RED V12) |
| :--- | :---: | :---: | :---: |
| **Primary Engine Cores** | Mercedes OM654 M / Jayem | Mercedes OM656 | RED A03 V12 |
| **Max Power Output** | $198\text{ kW}$ ($265\text{ hp}$) | $250\text{ kW}$ ($340\text{ hp}$) | $410\text{ kW}$ ($550\text{ hp}$) |
| **Engine Core Dry Mass** | $\sim 110\text{ kg}$ | $\sim 145\text{ kg}$ | $363\text{ kg}$ |
| **Battery Pack Capacity** | $15.4\text{ kWh}$ ($85.6\text{ kg}$) | $15.4\text{ kWh}$ ($85.6\text{ kg}$) | $25.0\text{ kWh}$ ($138.9\text{ kg}$) |
| **Payload Capacity** | **$200\text{ kg}$** | **$400\text{ kg}$** | **$800\text{ kg}$** |
| **Fuel Capacity** | **$250\text{ kg}$** | **$450\text{ kg}$** | **$800\text{ kg}$** |
| **Operating Empty Weight (OEW)** | $705.9\text{ kg}$ | $946.5\text{ kg}$ | $1,797.8\text{ kg}$ |
| **Maximum Takeoff Weight (MTOW)** | **$1,155.9\text{ kg}$** | **$1,796.5\text{ kg}$** | **$3,397.8\text{ kg}$** |
| **Wingspan ($b$)** | $11.73\text{ m}$ | $14.63\text{ m}$ | $20.12\text{ m}$ |
| **Wing Area ($S_{\text{ref}}$)** | $17.0\text{ m}^2$ | $26.42\text{ m}^2$ | $49.97\text{ m}^2$ |
| **Required Takeoff Shaft Power** | $174.9\text{ kW}$ | $271.9\text{ kW}$ | $514.3\text{ kW}$ |
| **Available Takeoff Shaft Power** | $278.0\text{ kW}$ | $330.0\text{ kW}$ | $490.0\text{ kW}$ (with 80kW boost) |
| **Takeoff Power Margin** | **$+103.1\text{ kW}$** | **$+58.1\text{ kW}$** | **$-24.3\text{ kW}$** *(Deficit)* |
| **Cruise Flight Endurance** | **$27.3\text{ hours}$** | **$31.7\text{ hours}$** | **$29.8\text{ hours}$** |
| **Maximum Flight Range** | **$6,013.6\text{ km}$** | **$6,964.7\text{ km}$** | **$6,546.4\text{ km}$** |

*\*Note: Sizing details for the subscale testbeds (Milestone A: ABS/Ender 3 and Milestone B: BHAVAR/Carbon) are detailed in the [design specification file](file:///F:/3D/Analyses/Hybrid%20BWB/spec_docs/hybrid_bwb_specification.md).*

---

## 5. Primary Structural Layout & Vibration Isolation (BHAVAR Process)

### 5.1 Composite Layup & Triple-Spar Wing Box
*   **BHAVAR Molding Process:** Used from Milestone B onwards to guarantee high-performance CFRP structures with void content below 1%.
    *   *Mold Structure:* 1st layer FRP 200gsm, 2nd layer 5mm closed-cell Divinycell foam, 3rd layer FRP 600/800gsm, utilizing an aluminium-powder-filled gelcoat ($50\,\mu\text{m}$ aluminum powder) to optimize heat transfer during cure.
    *   *Fasteners:* M6x5mm brass inserts spaced 50mm apart and wrapped in wet FRP strips.
    *   *Resin System:* Bisphenol-A (BPA) epoxy mixed with triethylenetetramine (TETA) hardener (100:13 stoichiometric ratio).
    *   *Consolidation:* TPU/Silicone bladders (90% deflated during dry layup) are routed through the wing box cavities for integrated, leak-proof fuel tanks. Post-infusion, bladders are pressurized to $1.2 - 2.0\text{ MPa}$ to suppress voids.
*   **Triple-Spar Layout:**
    *   *Front Spar (15% Chord):* Handles landing gear attachment loads and torsion.
    *   *Main Spar (45% Chord):* Primary structural spar reacting wing bending moments.
    *   *Rear Spar (70% Chord):* Supports the elevon hinges, rear pusher engine mounts, and EDF intake cowl frames.

### 5.2 Engine Mount Space Frame
*   **Material:** Welded 4130 Chromoly steel space frame (truss) that directly transfers engine torque and thrust loads to the main and rear spars of the central wing box.
*   **Vibration Dampening:** Tuned elastomeric isolators are mounted between the engine block brackets and the steel truss. These mounts are structurally calibrated to absorb the specific firing frequencies of the powerplants:
    *   *Inline-4 (OM654 M):* Isolates second-order engine harmonics ($80\text{ Hz}$ at $2,400\text{ RPM}$ cruise).
    *   *Inline-6 (OM656):* Isolates third-order engine harmonics ($120\text{ Hz}$ at $2,400\text{ RPM}$ cruise).
    *   *V12 (RED A03):* Isolates sixth-order engine harmonics ($240\text{ Hz}$ at $2,400\text{ RPM}$ cruise).

---

## 6. Relevant References from AERO_WIKI

*   [BHAVAR_Composite_Molding_Process.md](file:///F:/3D/AERO_WIKI/wiki/BHAVAR%20Composite%20Molding%20Process.md) - Exact resin stoichiometric ratio (100:13 BPA:TETA), aluminium powder thermal additives, bladder pressures (1.2-2.0 MPa), and mold layups.
*   [CONCEPTUAL_DESIGN_OPTIMIZATION_OF_A_BLENDED_WING_BODY_(BWB)_.md](file:///F:/3D/AERO_WIKI/wiki/CONCEPTUAL_DESIGN_OPTIMIZATION_OF_A_BLENDED_WING_BODY_(BWB)_.md) - BWB planform design and trim equations.
*   [YASA_Limited_Axial_Flux_Motors_For_Electric_Vehicles_YASA.md](file:///F:/3D/AERO_WIKI/wiki/YASA_Limited_Axial_Flux_Motors_For_Electric_Vehicles_YASA.md) - Axial-flux generator performance curves.
*   [aerodynamic_interference_between_pusher_propeller_slipstream.md](file:///F:/3D/AERO_WIKI/wiki/aerodynamic_interference_between_pusher_propeller_slipstream.md) - Behind-body pusher prop drag interactions.
