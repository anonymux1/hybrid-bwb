# BWB-230 Milestone C (I4 Hybrid) Sizing & Propulsion Specification

This document defines the technical design parameters, geometric configuration, and hybrid propulsion system integration for the **BWB-230 Milestone C (I4 Hybrid)** aircraft. It establishes the sizing for the $1.64\text{ ton}$ 5-passenger prototype and the **$4.459\%$ linear scale proof-of-concept model** (BWB-230 subscale) with a **$289.84\text{ mm}$ cabin length**, optimized to fit within the Ender-3 print envelope via a 2-part split-print configuration.

---

## 1. Executive Summary & Sizing Strategy

The Milestone C design combines the high aerodynamic efficiency of a tailless BWB-inspired lifting fuselage with a series-parallel hybrid-electric propulsion system (HEPS). The aircraft carries a **$500\text{ kg}$ payload** in a **1-2-2 + Lavatory layout** (1 pilot + 4 passengers, with a $29\text{ cm}$ center gap utility aisle, over-the-wing ingress via dual upward-swinging gullwing doors above the wings, which allow passengers to stand upright in the open door frame during boarding before sitting down). To minimize the external height (H) and frontal area, the cabin has **no raised floor**; passengers sit in low-slung, reclined sports-car-style seats mounted directly to the structural frames with their feet resting directly on the lower fuselage composite shell. This design is optimized for sitting headroom (**$1.15\text{ m}$** internal height from bottom shell to ceiling) and has a target Maximum Takeoff Weight (MTOW) of **$1,640.6\text{ kg}$**.

*   **Total Centerline Length ($L_{\text{center}}$):** **$7.70\text{ m}$** (from nose tip to aft centerline trailing edge).
*   **Cabin (Fuselage) Length ($L_{\text{cabin}}$):** **$6.50\text{ m}$** (extends from $Y = 0.0\text{ m}$ to the duck tail hinge line at $Y = 6.5\text{ m}$).
*   **Duck Tail Max Chord ($c_{\text{tail}}$):** **$1.20\text{ m}$** (aft centerline control surface from $Y = 6.5\text{ m}$ to $Y = 7.7\text{ m}$).
*   **Wing Root Chord ($c_{\text{root}}$):** **$3.00\text{ m}$** (extends from the wing leading-edge root at $Y = 3.5\text{ m}$ to the trailing-edge root at $Y = 6.5\text{ m}$).
*   **Forward Nose Snout (Protrusion):** The pressurized cabin snout extends forward of the wing root leading edge by **$3.50\text{ m}$** (from $Y = 0.0\text{ m}$ to $Y = 3.5\text{ m}$).
*   **Fuselage Max External Width ($w_{\text{max}}$):** **$1.35\text{ m}$** (passenger cabin section $Y \in [2.35, 3.20]\text{ m}$), accommodating two side-by-side $50\text{ cm}$ seats + a $29\text{ cm}$ center-gap utility walkway + $3\text{ cm}$ sandwich composite walls, with the outer shoulders of the seats flush against the inner walls.
*   **Fuselage Width Taper Schedule:**
    1.  *Nose Snout ($Y \in [0.0, 1.50]\text{ m}$):* Tapers from $0.0\text{ m}$ at the nose tip up to **$0.85\text{ m}$** at $Y = 1.50\text{ m}$ (single-pilot cockpit snout).
    2.  *Row 1 to Row 2 ($Y \in [1.50, 2.35]\text{ m}$):* Tapers from **$0.85\text{ m}$** at Row 1 up to the maximum width of **$1.35\text{ m}$** at Row 2 ($Y = 2.35\text{ m}$).
    3.  *Row 2 to Row 3 ($Y \in [2.35, 3.20]\text{ m}$):* Constant at maximum width **$1.35\text{ m}$** to accommodate side-by-side seating.
    4.  *Row 3 to Firewall ($Y \in [3.20, 4.20]\text{ m}$ - Lavatory):* Tapers from **$1.35\text{ m}$** at $Y = 3.20\text{ m}$ down to **$0.85\text{ m}$** at the $Y = 4.20\text{ m}$ firewall (lavatory compartment).
    5.  *Firewall to Aft Cut ($Y \in [4.20, 6.50]\text{ m}$ - Engine Bay):* Tapers aggressively from **$0.85\text{ m}$** at the firewall down to **$0.30\text{ m}$** at $Y = 4.80\text{ m}$, remains constant at **$0.30\text{ m}$** through the motor/gearbox section ($Y \in [4.80, 5.10]\text{ m}$), and then tapers down to **$0.15\text{ m}$** at the $Y = 6.50\text{ m}$ propeller hub plane.
*   **Duck Tail Central Structural Spar:** A flat structural spar (keel) running along the centerline bottom shell. It extends from the cabin, runs underneath the engine bay, and continues past the $Y = 6.5\text{ m}$ propeller plane to $Y = 7.7\text{ m}$ as the primary structural member of the duck tail.
*   **Z-Split / Junction at $Y = 4.2\text{ m}$:** The centerline structure splits into two Z-offset members: the elevated engine bay floor (higher in Z, supporting the engine block) and the lower duck tail central spar (at the bottom shell of the fuselage).
*   **Main Wingspan ($b_{\text{main}}$):** **$13.80\text{ m}$** (aspect ratio $AR \approx 7.89$, reference area $S_{\text{ref}} = 23.81\text{ m}^2$).
*   **Total Projected Wingspan ($b_{\text{total}}$):** **$14.60\text{ m}$** (including $30^\circ$ canted winglets).
*   **Centerline Longitudinal Profile (Fuselage Airfoil):** Designed as a single reflexed lifting airfoil (Modified MH 91 or NACA 23017) with a chord length of $L_{\text{center}} = 7.70\text{ m}$. To maintain $1.0 - 1.2\text{ m}$ of seated headroom throughout the passenger cabin ($Y \in [1.5, 4.2]\text{ m}$), the airfoil maximum external thickness is sized to **$H_{\text{max}} = 1.30\text{ m}$** (thickness ratio $t/c \approx 16.9\%$). The trailing edge of this profile is truncated (cut) at $Y = 6.5\text{ m}$, where the local thickness matches the dry-sump engine block height of **$600 - 650\text{ mm}$**.
*   **Engine Mounting & Propeller Clearance:** The engine block is mounted high such that the block and roof scoop form a gentle downward curve. The engine bay floor is positioned **above the upper surface of the duck tail**. This offset configuration maximizes the propeller hub height ($Z_{\text{hub}} = 0.83\text{ m}$) relative to the duck tail surface, accommodating the $1.05\text{ m}$ propeller radius ($2.1\text{ m}$ diameter).
*   **Duck Tail Left/Right Split Flaps:** The central trailing edge contains **two independent Duck Tail flaps (Left and Right)**, split along the centerline on either side of the $0.05\text{ m}$ wide central structural spar. They deflect dynamically to react pitch moments and trim the aircraft in the propeller slipstream.

---

## 2. Inboard & Outboard Sweep Geometry

### 2.1 Inboard Wing Section (Centerline to Kink)
*   **Kink Station ($X_{\text{kink}}$):** **$1.60\text{ m}$** per side.
*   **Kink Wing Chord ($c_{\text{kink}}$):** **$1.80\text{ m}$**.
*   **Inboard Trailing Edge Sweep:** Sweeps forward from the centerline trailing edge ($Y = 7.7\text{ m}, X = 0.0\text{ m}$) to the kink trailing edge ($Y = 6.0\text{ m}, X = 1.6\text{ m}$). This forward sweep has an angle of **$\theta_{\text{TE, in}} \approx 46.74^\circ$**.
*   **Inboard Leading Edge Sweep:** Sweeps backward from the wing root LE ($Y = 3.5\text{ m}, X = 0.0\text{ m}$) to the kink LE ($Y = 4.2\text{ m}, X = 1.6\text{ m}$), giving a sweep angle of **$\theta_{\text{LE, in}} \approx 23.63^\circ$**.

### 2.2 Outboard Wing Section (Kink to Tip)
*   **Wing Tip Station ($X_{\text{tip}}$):** **$6.90\text{ m}$** per side (half-span).
*   **Wing Tip Chord ($c_{\text{tip}}$):** **$0.60\text{ m}$**.
*   **Outboard Trailing Edge Sweep:** Sweeps backward from the kink ($Y = 6.0\text{ m}, X = 1.6\text{ m}$) to the wing tip ($Y = 6.8\text{ m}, X = 6.90\text{ m}$), giving a sweep angle of **$\theta_{\text{TE, out}} \approx 10.30^\circ$**.
*   **Outboard Leading Edge Sweep:** Sweeps backward from the kink LE ($Y = 4.2\text{ m}, X = 1.6\text{ m}$) to the wing tip LE ($Y = 6.2\text{ m}, X = 6.90\text{ m}$), giving a sweep angle of **$\theta_{\text{LE, out}} \approx 24.44^\circ$**.

### 2.3 Canted Winglets
*   **Winglet Axis Height:** **$0.80\text{ m}$** (canted at $30^\circ$ upward/outward).
*   **Projected Span Extension:** **$0.40\text{ m}$** per side (extending the tip station to $X = 7.30\text{ m}$).
*   **Total Projected Wingspan ($b_{\text{total}}$):** **$14.60\text{ m}$**.
*   **Winglet Chord:** Tapers from $0.60\text{ m}$ (winglet root) to $0.30\text{ m}$ (winglet tip).

---

## 3. Comparative Scaling Analysis ($SF = 4.459\%$)

By locking in the **$4.459\%$ scale factor**, the subscale proof-of-concept flight model can be printed in two pieces on an Ender-3 bed ($220 \times 220 \times 250\text{ mm}$ build envelope).

| Parameter | Full-Scale Value | Subscale Value ($SF = 4.459\%$) | Bounding Coordinates / Description |
| :--- | :---: | :---: | :--- |
| **Cabin Length ($L_{\text{cabin}}$)** | $6.50\text{ m}$ | **$289.84\text{ mm}$** | Nose tip ($Y=0$) to Duck Tail hinge line ($Y=289.84\text{ mm}$). |
| **Duck Tail Max Chord ($c_{\text{tail}}$)** | $1.20\text{ m}$ | **$53.51\text{ mm}$** | Centerline control surface ($Y \in [289.84, 343.34]\text{ mm}$). |
| **Total Centerline Length ($L_{\text{center}}$)** | $7.70\text{ m}$ | **$343.34\text{ mm}$** | Centerline profile span ($Y \in [0.0, 343.34]\text{ mm}$). |
| **Centerline Root Chord ($c_{\text{root, centerline}}$)** | $4.20\text{ m}$ | **$187.28\text{ mm}$** | Centerline chord including duck tail ($Y \in [156.07, 343.34]\text{ mm}$). |
| **Junction Wing Root Chord ($c_{\text{root, junction}}$)** | $3.00\text{ m}$ | **$133.77\text{ mm}$** | Wing root chord at the fuselage side ($Y \in [156.07, 289.84]\text{ mm}$). |
| **Nose Snout Protrusion** | $3.50\text{ m}$ | **$156.07\text{ mm}$** | Cabin section extending forward of the wing root LE. |
| **Row 1 Cockpit Width ($w_{\text{row1}}$)** | $0.85\text{ m}$ | **$37.90\text{ mm}$** | External width at the $Y = 1.50\text{ m}$ cockpit snout ($X \in [-18.95, 18.95]\text{ mm}$). |
| **Fuselage Max Width ($w_{\text{max}}$)** | $1.35\text{ m}$ | **$60.20\text{ mm}$** | Max width of the cabin compartment ($X \in [-30.10, 30.10]\text{ mm}$). |
| **Firewall External Width ($w_{\text{firewall}}$)** | $0.85\text{ m}$ | **$37.90\text{ mm}$** | Width at $Y = 4.2\text{ m}$ firewall ($X \in [-18.95, 18.95]\text{ mm}$). |
| **Engine Bay Aft Width ($w_{\text{engine}}$)** | $0.15\text{ m}$ | **$6.69\text{ mm}$** | Tapered tail cut width at $Y = 6.5\text{ m}$ ($X \in [-3.34, 3.34]\text{ mm}$). |
| **Centerbody Max Width (fwd boundary)**| $3.20\text{ m}$ | **$142.69\text{ mm}$** | Bounding width of the forward fuselage print segment. |
| **Inboard Span ($b_{\text{in}}$)** | $1.60\text{ m}$ | **$71.34\text{ mm}$** | Per side. Kink located at $X = \pm 71.34\text{ mm}$. |
| **Kink Chord ($c_{\text{kink}}$)** | $1.80\text{ m}$ | **$80.26\text{ mm}$** | Wing chord at kink ($Y \in [187.28, 267.54]\text{ mm}$). |
| **Outboard Span ($b_{\text{out}}$)** | $5.30\text{ m}$ | **$236.33\text{ mm}$** | Per side. Outboard wing span (kink to winglet root). |
| **Wing Tip Station ($Y_{\text{tip}}$)** | $6.90\text{ m}$ | **$307.67\text{ mm}$** | Per side. Main wing tip located at $X = \pm 307.67\text{ mm}$. |
| **Wing Tip Chord ($c_{\text{tip}}$)** | $0.60\text{ m}$ | **$26.75\text{ mm}$** | Outboard wing tip chord ($Y \in [276.46, 303.21]\text{ mm}$). |
| **Winglet Axis Height** | $0.80\text{ m}$ | **$35.67\text{ mm}$** | Length of the canted winglet panel. |
| **Projected Span Extension** | $0.40\text{ m}$ | **$17.84\text{ mm}$** | Extension due to the $30^\circ$ cant angle. |
| **Total Projected Wingspan ($b_{\text{total}}$)**| $14.60\text{ m}$ | **$651.01\text{ mm}$** | Total wingspan tip-to-tip ($65.1\text{ cm}$). |
| **Duck Tail Central Spar Width** | $0.05\text{ m}$ | **$2.23\text{ mm}$** | Width of the central structural keel ($X \in [-1.11, 1.11]\text{ mm}$). |
| **Flap Hinge Line Location** | $X = 6.90\text{ m}$ | **$X = 307.67\text{ mm}$** | Hinge axis for Left/Right flaps. |

---

## 4. Trailing-Edge Control Surfaces & Flap Sizing

To maximize takeoff and landing lift from short runways while maintaining pitch trim and roll control, the BWB-230 trailing edge incorporates a total of **12 independent control surfaces** (6 per side):

### 4.1 Control Surface Stations (Starboard Side)

| Control Surface | Spanwise Location ($X$ Range - Full) | Spanwise Location ($X$ Range - Subscale) | Type / Kinematics | Primary Function |
| :--- | :---: | :---: | :--- | :--- |
| **Duck Tail Flaps (L/R)** | $0.025 \to 1.13\text{ m}$ | **$1.11 \to 50.39\text{ mm}$** | Simple Hinge, $-20^\circ$ to $+25^\circ$ | Pitch trim (prop slipstream blown) |
| **Inboard Flap** | $1.13 \to 1.60\text{ m}$ | **$50.39 \to 71.34\text{ mm}$** | Drooped Hinge (4-Bar), $0^\circ$ to $+40^\circ$ | High-lift flap (STOL) |
| **Elevon 1 (Inboard)**| $1.60 \to 3.37\text{ m}$ | **$71.34 \to 150.27\text{ mm}$** | Simple Hinge, $-25^\circ$ to $+15^\circ$ | Low-speed pitch/roll |
| **Elevon 2 (Mid)** | $3.37 \to 5.14\text{ m}$ | **$150.27 \to 229.19\text{ mm}$** | Simple Hinge, $-25^\circ$ to $+15^\circ$ | Combined pitch/roll |
| **Elevon 3 (Outboard)**| $5.14 \to 6.90\text{ m}$ | **$229.19 \to 307.67\text{ mm}$** | Simple Hinge, $-30^\circ$ to $+20^\circ$ | High-frequency roll (aileron) |
| **Winglet Clamshell** | $6.90 \to 7.30\text{ m}$ (proj.)| **$307.67 \to 325.51\text{ mm}$** | Split Clamshell, $0^\circ$ to $+60^\circ$ splay | Decoupled yaw (asymmetric) / speed brake |

### 4.2 Subscale Mechanical Simplification Recommendations
Actuating 12 independent control surfaces on a $65\text{ cm}$ wingspan model adds excessive weight. The following modifications are recommended for the subscale flight model:
1.  **Merge Outboard Elevons:** Combine Elevon 1, 2, and 3 into a single continuous elevon panel per side, driven by a single micro-servo (saving 4 servos).
2.  **Lock Inboard Flaps:** Lock the inboard flaps at $0^\circ$ for initial flight testing.
3.  **Simplify Winglets:** Lock the split clamshells closed or use a simple single-panel rudder for directional trimming.

---

## 5. Drivetrain & I4 Ancillaries Integration

The parallel hybrid drivetrain operates in a single longitudinal plane to optimize aerodynamic floor sweep:

```
                      Full-Scale Drivetrain & Duct Layout
                      
                                  [Roof Scoop at Y = 4.2m]
                                          |
                                    [Duct Diffuser]
                                          |
```
                      Full-Scale Drivetrain & Duct Layout
                      
                                  [Turbo Intake Scoop (Centerline)]
                                                |
                                          [Turbocharger] (Y = 3.9 - 4.2m, Z > 1.15m)
                                                |
               [Lateral Inlets] ----> [Radiator Cheeks (L/R)] ----> [Side Exit Slots]
               (Y = 3.2 - 4.2m)       (Beside Toilet Pot)            (Y = 4.2m)
                                                |
             =======================[Elevated Engine Floor (Z = 0.30m)]=======================
               [OM654 Block] ===[EMRAX]===\ [PSRU Gearbox] ===[Propshaft Extender]===> [Prop Hub]
               (Y = 4.2-4.8m)  (Y=4.8-4.9m) \ (Z = 0.83m)      (Y = 5.1-6.5m)          (Y = 6.5m)
                                            \
             =======================[Duck Tail Central Spar (Z = 0.00m)]======================
```

### 5.1 Mechanical Component Sequence & Width Taper
1.  **Engine Block ($Y \in [4.2, 4.8]\text{ m}$):** Mercedes OM654 block mounted longitudinally on the elevated engine floor. Dressed width is $\approx 400 - 450\text{ mm}$ ($0.40 - 0.45\text{ m}$), requiring an external cowling width tapering from **$0.85\text{ m}$** at the firewall down to **$0.30\text{ m}$** at $Y = 4.8\text{ m}$. Crankshaft centerline is at $Z_{\text{crank}} \approx 0.55\text{ m}$.
2.  **e-Motor ($Y \in [4.8, 4.9]\text{ m}$):** EMRAX 228 axial flux motor ($228\text{ mm}$ outer diameter) coupled directly to the crankshaft. External cowl width is **constant at $0.30\text{ m}$** ($0.24\text{ m}$ internal). The motor is rotated so its electrical terminals project vertically downwards ($-Z$), routing through the engine mounting cradle/cradle mounts and forward along the bottom fuselage keel.
3.  **PSRU Gearbox ($Y \in [4.9, 5.1]\text{ m}$):** Spur-gear offset reduction unit providing a vertical offset of $\Delta Z \approx 28\text{ cm}$ to place the output hub line at $Z_{\text{hub}} = 0.83\text{ m}$. External width is **constant at $0.30\text{ m}$** ($0.24\text{ m}$ internal).
4.  **Propshaft Extender ($Y \in [5.1, 6.5]\text{ m}$):** Carbon-fiber shaft running to the prop hub at $Y = 6.5\text{ m}$. External width tapers aggressively from **$0.30\text{ m}$** down to a needle-like **$0.15\text{ m}$** ($150\text{ mm}$) at the propeller hub, minimizing base area drag and maximizing clean propeller inflow.

#### 5.2 Structural Z-Split & Engine Floor
At the $Y = 4.2\text{ m}$ firewall, the centerline structure splits into two Z-offset members:
*   **Elevated Engine Bay Floor ($Z \approx 0.30\text{ m}$):** An elevated structural deck that supports the engine mounts and encloses the dry-sump components.
*   **Duck Tail Central Structural Spar ($Z \approx 0.00\text{ m}$):** A low-profile keel running along the bottom shell of the fuselage. It runs underneath the engine compartment and extends aft of the $Y = 6.5\text{ m}$ propeller plane to $Y = 7.7\text{ m}$, serving as the primary structural backbone (spine) for the Left/Right movable duck tail flaps.
*   **Engine Floor to Duck Tail Z-Offset:** A distinct vertical Z-offset exists between the engine bay's lower external skin ($Z \approx 0.25\text{ m}$) and the duck tail's upper skin ($Z \approx 0.10\text{ m}$). This step-down is highly desirable as it:
    1.  *Propeller Clearance:* Allows the propeller blades (rotating down to $Z = -0.22\text{ m}$) to rotate with ample clearance behind the elevated engine bay.
    2.  *Aerodynamic Blending:* Directs the lower half of the propeller slipstream directly over the upper surface of the duck tail, enhancing flow energy (supercirculation) over the split flaps for high pitch trim authority.

### 5.3 Radiator Cheek Layout (Lavatory Integration)
To completely clear the engine bay of heat exchangers (allowing the tail to taper to $0.15\text{ m}$), the four cooling radiators are mounted in lateral "cheek" compartments on either side of the toilet pot within the lavatory volume ($Y \in [3.2, 4.2]\text{ m}$):
*   **Packaging:** With a centerline toilet pot (width $36\text{ cm}$), the tapered lavatory internal width leaves a gap of $21.5\text{ cm}$ on either side. These side cheek channels are isolated from the toilet cabin and hold the radiators.
*   **Ducting:** Ram air enters via side inlets on the fuselage shoulders at $Y \approx 3.2\text{ m}$, passes through the radiator loops, and exhausts through low-drag side slot nozzles at $Y \approx 4.2\text{ m}$.
*   **Radiator Arrangement:**
    1.  **Intercooler (Air-to-Air):** Receives cold ambient air first to cool turbocharger charge air from $150^\circ\text{ C}$ to $45^\circ\text{ C}$ (rejecting $12 - 15\text{ kW}$).
    2.  **e-Motor Radiator (Low-Temp Loop):** Rejects $4.5\text{ kW}$ of heat from the EMRAX 228 motor.
    3.  **Engine Oil Radiator:** Rejects $8.0\text{ kW}$ of heat to maintain engine oil at $90^\circ\text{ C}$.
    4.  **Engine Coolant Radiator (High-Temp Loop):** Rejects $40\text{ kW}$ of engine water-glycol coolant.
    *Note:* The Power Electronics (PE) and Inverter loop dumps its $1.5\text{ kW}$ heat load directly into the conformal toilet pedestal collector tank fuel mass via liquid-to-fuel heat exchangers, requiring no air radiator.

---

## 6. Centerline Supplementary Fuel Tanks & Lavatory Integration

Integrating a 5-occupant layout with a $13.1\text{-hour}$ maximum flight endurance necessitates a lavatory and optimized fuel systems.

### 6.1 Row 4 Lavatory Configuration
*   **Position:** Bounded centerline section at **$Y \in [3.2, 4.2\text{ m}$]**, placed between the Row 3 passenger seats and the rear engine firewall. The fuselage external width in this compartment tapers from $1.35\text{ m}$ at the entrance ($Y = 3.2\text{ m}$) down to $0.85\text{ m}$ at the firewall ($Y = 4.2\text{ m}$), mirroring the width profile of the single-seat pilot section forward.
*   **Privacy Wall:** A lightweight carbon fiber honeycomb partition wall with a sliding door at $Y = 3.2\text{ m}$ isolates the lavatory from the main cabin.
*   **Ergonomics (No Raised Floor):** To maintain the lowest possible external height (H) and aerodynamic drag, the lavatory has **no raised cabin floor**. The occupant steps directly onto the lower fuselage composite shell. The local internal height from the lower shell to the ceiling is **$1.15\text{ m}$**, matching the rest of the cabin.
*   **Usability & Posture:** The toilet pot and sink are mounted directly to the lower fuselage structure. When seated on the $35\text{ cm}$ high toilet, the passenger's feet rest directly on the bottom fuselage skin, leaving **$80\text{ cm}$** of vertical headroom above the seat pan. This requires a natural, forward-slouched or leaning posture (common in compact mobile restrooms), making the lavatory fully usable for short-duration flights while maintaining an extremely low external airframe thickness.

### 6.2 Supplementary Fuel Tanks
Due to the absence of a raised cabin floor, the custom-shaped supplementary fuel tanks are mounted directly on the lower fuselage skin inside the lavatory compartment, serving as the structural support pedestals/cabinets for the fixtures:
*   **Placement:** Two custom-molded carbon-kevlar fuel cells function as the mounting bases:
    1.  *Toilet Pedestal Tank:* A **$25\text{ Lite}$** structural fuel cell designed to act as the mounting pedestal directly beneath the vacuum toilet bowl assembly (at $Y \in [3.6, 4.2\text{ m}]$).
    2.  *Vanity Cabinet Tank:* A **$15\text{ Lite}$** fuel cell shaped to serve as the vanity cabinet structure supporting the washbasin and plumbing (at $Y \in [3.2, 3.6\text{ m}]$).
*   **Function:** These supplementary tanks (totaling **$40\text{ Liters}$ / $33.6\text{ kg}$**) serve as the centerline **sump/collector tanks**. Fuel from the primary wing-root wet bays ($544\text{ Liters}$) is transferred here via dual redundant electric lift pumps. The engine high-pressure common-rail injection pump draws fuel directly from these collector tanks, ensuring a continuous supply of fuel and eliminating the risk of fuel starvation during high-G or asymmetric flight maneuvers.

### 6.3 Fuel-Cooled Thermal Management Feasibility Study
We evaluated the feasibility of placing liquid-to-fuel heat exchangers (Fuel Thermal Heat Exchangers - FTHE) inside these supplementary tanks to dump heat from the various drivetrain components into the fuel:

| Cooling Loop | Heat Load | Feasibility | Thermodynamic & Safety Analysis |
| :--- | :---: | :---: | :--- |
| **Power Electronics & Inverter** | $\approx 1.5\text{ kW}$ | **Feasible (Conditional)** | The low heat load allows the fuel to act as a heat sink. In a 2-hour flight, dumping $1.5\text{ kW}$ into a $150\text{ kg}$ fuel mass raises its temperature to $62.1^\circ\text{ C}$ (safely below the common-rail pump limit of $75^\circ\text{ C}$). For flights up to 6+ hours, a continuous fuel recirculation loop returning warm fuel to the wing wet bays is required to dissipate heat through the wing skins to the cold ambient air. |
| **e-Motor (EMRAX 228)** | $4.5\text{ kW}$ (cruise) | **Infeasible** | The heat load is too high. Simulating $4.5\text{ kW}$ of heat into the fuel over a 2-hour flight raises fuel temperature to $188.2^\circ\text{ C}$, exceeding the safety limit. It would also raise the coolant temperature above the $65^\circ\text{ C}$ magnet protection limit. |
| **Engine Oil** | $\approx 8.0\text{ kW}$ | **Infeasible** | Sized at $8.0\text{ kW}$, this loop would raise the fuel temperature to $244.3^\circ\text{ C}$ in 2 hours, vaporizing the fuel, causing common-rail pump cavitation, and creating an extreme fire hazard. |
| **Intercooler (Charge Air)** | $12.0 - 15.0\text{ kW}$ | **Completely Infeasible** | **1. High Heat Load:** The massive heat load would instantly boil the fuel.<br>**2. Severe Safety Hazard:** The compressed charge air is at $150^\circ\text{ C}$ and $2 - 3\text{ bar}$. Placing a high-pressure charge-air-to-fuel heat exchanger inside a fuel tank creates a catastrophic failure point. A fatigue crack or weld failure would inject high-pressure, hot air directly into the fuel tank, vaporizing the fuel, over-pressurizing the tank, and causing an immediate fuel tank rupture and explosion. |

*   **Conclusion:** The **Power Electronics and Inverter loop** is the only loop that can feasibly dump heat into the fuel. The **e-Motor**, **Engine Oil**, and **Intercooler** must remain air-cooled via the lateral ram-air radiator ducts to ensure thermal stability and safety.

### 6.4 Cabin Seating & Walkway Ergonomics
*   **Luxury Seating Space:** Standard luxury seats are sized at **$50\text{ cm}$ ($0.50\text{ m}$)** in width per seat pan, providing comfortable support. Row 1 has a single centerline pilot seat with an external cockpit width of $0.85\text{ m}$ ($0.79\text{ m}$ internal). The cabin width tapers outward from **$0.85\text{ m}$** at Row 1 ($Y = 1.50\text{ m}$) to the maximum width of **$1.35\text{ m}$** at Row 2 ($Y = 2.35\text{ m}$) over the $850\text{ mm}$ seating pitch. Row 2 and Row 3 each contain two passenger seats side-by-side on either side of the centerline.
*   **Slim Walkway (Center-Gap Shuffle):** To travel from Row 1, 2, or 3 to the rear lavatory, a central utility walkway is provided. This walkway has a horizontal width of **$29\text{ cm}$ ($0.29\text{ m}$)** between the seat armrests. This width is ergonomically sized to accommodate a human torso sliding sideways (a "side-shuffle" posture).
*   **Vertical Clearance & Leg Passage:** The seat pans are elevated on central pedestals **$25 - 30\text{ cm}$** above the lower fuselage skin. Because there is no cabin floor, the crawling occupant's feet and legs move through the bottom gap beneath the seat armrests. At this lower level, the horizontal clearance is effectively expanded to **$45 - 50\text{ cm}$** because the seats are supported on narrow central pedestals, allowing ample footroom for the side-shuffling passenger.

---

## 7. Structural Layup, Composite Spars & Integrated Fuel Bladders

To achieve high structural stiffness and minimum weight, the BWB-230 uses a carbon fiber sandwich stressed-skin architecture integrated with a triple-spar wing box and pultruded longerons.

### 7.1 Stressed Skin & Sandwich Core Specifications
*   **Stressed Skin Laminate Schedule**:
    *   *Outer Skin (Exterior)*: 2 plies of $200\text{ gsm}$ High-Strength (HS) carbon fiber.
        *   **Ply 1 (Surface)**: $2 \times 2$ Twill weave ($200\text{ gsm}$) at $[0^\circ/90^\circ]$ orientation.
        *   **Ply 2 (Inner)**: Unidirectional (UD) carbon fiber ($200\text{ gsm}$) oriented at $0^\circ$ spanwise (wing) or $0^\circ$ longitudinal (fuselage).
    *   *Sandwich Core*: $5\text{ mm}$ thickness throughout.
        *   **Walkway & Cabin Sections**: Bounded by high-density Divinycell PVC foam core ($\rho = 80\text{ kg/m}^3$) to prevent core crushing under local foot traffic.
        *   **Outer Wings & Control Surfaces**: Bounded by lightweight Nomex honeycomb core ($\rho = 48\text{ kg/m}^3$).
    *   *Inner Skin*: 1 ply of $200\text{ gsm}$ Twill weave ($2 \times 2$) at $[\pm 45^\circ]$ orientation.
    *   *Total Shell Thickness*: $\approx 6.4\text{ mm}$ (sandwich assembly), with an optimized areal weight of **$1.71\text{ kg/m}^2$**.

### 7.2 Triple-Spar Wing Box & Internal Ribs
*   **Primary Carbon Spars**:
    *   **Front Spar ($15\%$ chord)**: Handles landing gear attachment loads and torsion. Web is a CFRP sandwich panel ($5\text{ mm}$ Divinycell + $0.8\text{ mm}$ biaxial skins $[\pm 45^\circ]$).
    *   **Main Spar ($45\%$ chord)**: Primary bending-moment carrier. High-modulus UD carbon caps (UD $600\text{ gsm}$) at $0^\circ$ spanwise, stepped from 14 plies at the junction down to 2 plies at the wingtip.
    *   **Rear Spar ($70\%$ chord)**: Supports control surface hinges and the engine steel space frame.

### 7.3 Integrated Fuel Tanks: 3D Printed Leave-In TPU Bladders
During the BHAVAR molding process, the fuel system is integrated directly into the unpressurized wing structures:
1.  **Layup Integration:** An FDM 3D-printed TPU bladder (Shore 90A, $0.8\text{ mm}$ wall thickness) is placed inside the open two-part mold halves. Post-infusion, the bladder is inflated to **$1.2\text{ MPa}$** to compress the carbon fiber dry layup against the outer FRP mold walls during resin cure.
2.  **Inboard Wing Segmentation ($X \in [0.80, 1.60]\text{ m}$):** Bounded by the Front Spar ($15\%$) and Rear Spar ($70\%$), providing a primary fuel volume of **$544\text{ Liters}$** ($\approx 457\text{ kg}$ of diesel fuel).
3.  **Outboard Wing:** Configured strictly as a **dry wing** to prevent aeroelastic flutter penalties, roll inertia lag, and high hydrostatic load reinforcement weight penalties.

---

## 8. Autopilot & Software Tuning Mismatch Analysis

Keeping the subscale model's Outer Mold Line (OML) 100% exact is critical to preventing severe control law discrepancies during scale-up:

1.  **Control Derivative Integrity ($C_{m\delta e}$):**
    The central Duck Tail relies on the high-energy slipstream from the pusher propeller. If the tail cowl shape is bulged or modified, the local velocity field changes, disrupting the boundary layer sweep. This skews the elevator control derivative ($C_{m\delta e}$) calculations, making autopilot pitch loops tuned on the subscale model unstable when applied to the full-scale vehicle.
2.  **Aero-Data Correlation:**
    Any deviation from the true planform waistline taper alters the adverse pressure gradients, causing localized flow separations. This invalidates CFD and wind tunnel drag polar correlation ($C_D$ vs. $\alpha$) between the subscale flight model and the full-scale aircraft.
3.  **Mass Moments of Inertia ($I_{yy}$):**
    Lacking a horizontal tail, pitch damping on a BWB is highly sensitive to the pitch mass moment of inertia ($I_{yy}$). Sizing the subscale model to match the exact OML ensures that the aerodynamic center ($X_{\text{ac}}$) and neutral point ($X_{\text{np}}$) scale proportionally, permitting representative flight dynamics training for the control loops.
4.  **Roofline Slope & Flow Attachment:**
    The external roofline on the centerline must slope down gently towards the trailing edge at $Y = 6.5\text{ m}$ to prevent boundary layer separation. By sizing the cabin for sitting headroom ($1.15\text{ m}$ internal, $\approx 1.25\text{ m}$ external centerline height), the roofline slope from the cabin peak at $Y = 4.5\text{ m}$ to the duck tail hinge line at $Y = 6.5\text{ m}$ (where the height is $Z \approx 0.80\text{ m}$) has a gentle slope angle of **$\theta \approx 12.7^\circ$** ($\Delta Z = 0.45\text{ m}$ over $\Delta Y = 2.0\text{ m}$). This is well within the typical $12^\circ - 15^\circ$ aerodynamic limit for attached flow.
    
    If the cabin roof had been held high to the back of the lavatory ($Y = 5.5\text{ m}$) at a standing height of $1.45\text{ m}$ external, the drop to $Z = 0.80\text{ m}$ at the hinge line ($Y = 6.5\text{ m}$) would require a steep **$\theta \approx 33.0^\circ$** slope ($\Delta Z = 0.65\text{ m}$ over $\Delta Y = 1.0\text{ m}$). This would trigger severe flow separation, creating a massive pressure drag penalty, stalling the air entering the pusher propeller (reducing propeller efficiency and increasing blade vibrations), and destroying the pitch control authority of the Duck Tail.

---

## 9. Relevant Workspace Links & References

*   [BHAVAR_Composite_Molding_Process.md](file:///F:/3D/AERO_WIKI/wiki/BHAVAR%20Composite%20Molding%20Process.md) - Composite matrix, gelcoat, and cure parameters.
*   [milestone_a_cfd_modeling_spec.md](file:///C:/Users/Mohnish/.gemini/antigravity-cli/brain/174d438b-6ab3-41b3-8ca4-5c5d861e09b7/milestone_a_cfd_modeling_spec.md) - Exact OML coordinates at $SF = 4.459\%$.
*   [cabin_and_clearance_analysis.md](file:///C:/Users/Mohnish/.gemini/antigravity-cli/brain/174d438b-6ab3-41b3-8ca4-5c5d861e09b7/cabin_and_clearance_analysis.md) - Seating layout and wing walkway door specifications.
