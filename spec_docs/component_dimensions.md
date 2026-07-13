# Hybrid BWB Major Component Dimensions and Mass Database

This document lists the physical dimensions, volumes, and masses of the major components across all design milestones (Milestones A to F) and variants of the Hybrid Blended Wing Body (BWB) aircraft.

---

## 1. Primary Internal Combustion Engines (ICE Cores)

Centerline-mounted turbodiesel powerplants serve as the primary mechanical and electrical power source during cruise.

### 1.1 Mercedes-Benz OM654 M (Stripped I4 Block + Manifolds)
*   **Component Name:** Mercedes-Benz OM654 M inline-4 block (excluding turbocharger)
*   **Design Milestones:** 
    *   **Milestone C (Baseline Parallel Hybrid):** 1× Engine (propeller drive + generator)
    *   **Milestone D (Full HDEP Blown Flaps):** 1× Engine (propeller drive + generator + EDF power)
*   **Geometry Type:** Cuboid
*   **Individual Dimensions:**
    *   Length ($L$, longitudinal Y-axis): $500.0\text{ mm}$ ($50.0\text{ cm}$) — *block only, excluding front accessories and relocated turbo.*
    *   Width ($W$, lateral X-axis): **$250.0\text{ mm}$** ($25.0\text{ cm}$) — *stripped width including intake/exhaust manifolds hugging the block.*
    *   Height ($H$, vertical Z-axis): **$500.0\text{ mm}$** ($50.0\text{ cm}$) — *valve cover to low-profile dry sump pan.*
*   **Volume Calculation:**
    $$V = L \cdot W \cdot H = 50.0 \cdot 25.0 \cdot 50.0 = 62,500.0\text{ cm}^3 \approx \mathbf{62.50\text{ L}}$$
*   **Mass:** **102.0 kg** (stripped dry block + manifolds; relocated turbo adds another 8.0 kg to yield 110.0 kg total core weight)

### 1.2 Mercedes-Benz OM656 (Stripped I6 Block + Manifolds)
*   **Component Name:** Mercedes-Benz OM656 inline-6 block (excluding turbocharger)
*   **Design Milestones:** Milestone E (I6 HDEP - Heavy Cargo)
*   **Geometry Type:** Cuboid
*   **Individual Dimensions:**
    *   Length ($L$, longitudinal Y-axis): $750.0\text{ mm}$ ($75.0\text{ cm}$)
    *   Width ($W$, lateral X-axis): **$280.0\text{ mm}$** ($28.0\text{ cm}$)
    *   Height ($H$, vertical Z-axis): **$540.0\text{ mm}$** ($54.0\text{ cm}$)
*   **Volume Calculation:**
    $$V = L \cdot W \cdot H = 75.0 \cdot 28.0 \cdot 54.0 = 113,400.0\text{ cm}^3 \approx \mathbf{113.40\text{ L}}$$
*   **Mass:** **134.5 kg** (stripped dry block; relocated turbo adds another 10.5 kg to yield 145.0 kg total core weight)

### 1.3 RED Aviation V12 (RED A03 Core)
*   **Component Name:** RED A03 V12 aircraft diesel engine (integrated twin-turbo block)
*   **Design Milestones:** Milestone F (V12 HDEP - Regional Hybrid Shuttle)
*   **Geometry Type:** Cuboid
*   **Individual Dimensions:**
    *   Length ($L$): $1,100.0\text{ mm}$ ($110.0\text{ cm}$)
    *   Width ($W$): $841.0\text{ mm}$ ($84.1\text{ cm}$)
    *   Height ($H$): $975.0\text{ mm}$ ($97.5\text{ cm}$)
*   **Volume Calculation:**
    $$V = L \cdot W \cdot H = 110.0 \cdot 84.1 \cdot 97.5 = 901,972.5\text{ cm}^3 \approx \mathbf{901.97\text{ L}}$$
*   **Mass:** **320.0 kg** (stripped dry core engine weight; full installation group is 396.0 kg)

### 1.4 Custom Relocated Turbocharger Assembly (Milestones C & D)
*   **Component Name:** Single High-Pressure Turbocharger Assembly
*   **Design Milestones:** Milestones C and D (mounted forward of engine block at Y = 3.9 - 4.2m, Z > 1.15m)
*   **Geometry Type:** Cuboid/Cylinder Envelope
*   **Individual Dimensions:**
    *   Length ($L$, longitudinal Y-axis): $220.0\text{ mm}$ ($22.0\text{ cm}$)
    *   Width ($W$, lateral X-axis): $200.0\text{ mm}$ ($20.0\text{ cm}$)
    *   Height ($H$, vertical Z-axis): $200.0\text{ mm}$ ($20.0\text{ cm}$)
*   **Volume Calculation:**
    $$V = L \cdot W \cdot H = 22.0 \cdot 20.0 \cdot 20.0 = 8,800.0\text{ cm}^3 \approx \mathbf{8.80\text{ L}}$$
*   **Mass:** **8.0 kg**

### 1.5 Custom Relocated Turbocharger Assembly (Milestone E)
*   **Component Name:** Single High-Pressure Turbocharger Assembly (Expanded)
*   **Design Milestones:** Milestone E (mounted forward of engine block)
*   **Geometry Type:** Cuboid/Cylinder Envelope
*   **Individual Dimensions:**
    *   Length ($L$, longitudinal Y-axis): $260.0\text{ mm}$ ($26.0\text{ cm}$)
    *   Width ($W$, lateral X-axis): $220.0\text{ mm}$ ($22.0\text{ cm}$)
    *   Height ($H$, vertical Z-axis): $220.0\text{ mm}$ ($22.0\text{ cm}$)
*   **Volume Calculation:**
    $$V = L \cdot W \cdot H = 26.0 \cdot 22.0 \cdot 22.0 = 12,584.0\text{ cm}^3 \approx \mathbf{12.58\text{ L}}$$
*   **Mass:** **10.5 kg**

---

## 2. Parallel Hybrid e-Motors & Generators

Electric machines provide torque boost on the propeller shaft and generate high-voltage electricity for the DC bus.

### 2.1 EMRAX 228 Axial-Flux Motor (Pusher Shaft E-Boost)
*   **Component Name:** EMRAX 228 Axial-Flux e-Motor
*   **Design Milestones:** Milestones C, D, and E (coupled directly inline on the crankshaft)
*   **Geometry Type:** Cylindrical (Pancake)
*   **Individual Dimensions:**
    *   Outer Diameter ($D$): $228.0\text{ mm}$ (Radius $R = 114.0\text{ mm}$ / $11.4\text{ cm}$)
    *   Axial Depth/Thickness ($H$): $86.0\text{ mm}$ ($8.6\text{ cm}$)
*   **Volume Calculation:**
    $$V = \pi \cdot R^2 \cdot H = \pi \cdot 11.4^2 \cdot 8.6 \approx 3,511.2\text{ cm}^3 \approx \mathbf{3.51\text{ L}}$$
*   **Mass:** **12.3 kg** per motor core

### 2.2 YASA-class Axial-Flux Generator (250 kWe Class)
*   **Component Name:** YASA-class High-Power Generator
*   **Design Milestones:** Milestones C, D, E, and F (driven via gearbox secondary shaft)
*   **Geometry Type:** Cylindrical (Pancake)
*   **Individual Dimensions:**
    *   Outer Diameter ($D$): $320.0\text{ mm}$ (Radius $R = 160.0\text{ mm}$ / $16.0\text{ cm}$)
    *   Axial Depth/Thickness ($H$): $128.0\text{ mm}$ ($12.8\text{ cm}$)
*   **Volume Calculation:**
    $$V = \pi \cdot R^2 \cdot H = \pi \cdot 16.0^2 \cdot 12.8 \approx 10,294.4\text{ cm}^3 \approx \mathbf{10.29\text{ L}}$$
*   **Mass:** **15.0 kg** total generator group weight (13.0 kg core + 2.0 kg coupling flange)

### 2.3 Milestone A Propulsion Motor (Subscale)
*   **Component Name:** 2812 Brushless Outrunner Motor (900KV)
*   **Design Milestones:** Milestone A (Subscale Proof-of-Concept)
*   **Geometry Type:** Cylindrical
*   **Individual Dimensions:**
    *   Casing Diameter ($D$): $35.0\text{ mm}$ (Radius $R = 17.5\text{ mm}$ / $1.75\text{ cm}$)
    *   Height ($H$): $30.0\text{ mm}$ ($3.0\text{ cm}$)
*   **Volume Calculation:**
    $$V = \pi \cdot R^2 \cdot H = \pi \cdot 1.75^2 \cdot 3.0 \approx 28.86\text{ cm}^3 \approx \mathbf{0.029\text{ L}}$$
*   **Mass:** **90.0 g** (0.090 kg) each

---

## 3. Distributed Electric Propulsion (EDFs)

Electric ducted fans embedded in the upper aft centerbody blow air over the trailing-edge split flaps for high lift (USB).

### 3.1 Distributed EDF Unit ($120\text{ mm}$ class)
*   **Component Name:** 120mm High-Performance Electric Ducted Fan
*   **Design Milestones:** Milestones D, E, and F (6 units embedded per aircraft)
*   **Geometry Type:** Cylindrical (Duct Envelope)
*   **Individual Dimensions:**
    *   Outer Diameter ($D$): $120.0\text{ mm}$ (Radius $R = 60.0\text{ mm}$ / $6.0\text{ cm}$)
    *   Axial Length ($H$): $150.0\text{ mm}$ ($15.0\text{ cm}$)
*   **Volume Calculation:**
    $$V = \pi \cdot R^2 \cdot H = \pi \cdot 6.0^2 \cdot 15.0 \approx 1,696.5\text{ cm}^3 \approx \mathbf{1.70\text{ L}}$$
*   **Mass:** **1.8 kg** per unit (includes integrated high-voltage ESC, motor, fan blades, carbon shroud casing)
*   **Combined Array (6× units):** **10.8 kg** combined weight / **10.2 L** total volume

---

## 4. Drivetrain & Transmission Components

Transmission components route engine and motor torque to the pusher propeller.

### 4.1 PSRU Offset Reduction Gearbox
*   **Component Name:** Parallel Shaft Reduction Unit (Offset Gearbox)
*   **Design Milestones:** Milestones C, D, and E (provides 28 cm vertical offset to propeller centerline)
*   **Geometry Type:** Cuboid
*   **Individual Dimensions:**
    *   Length ($L$, longitudinal Y-axis): $200.0\text{ mm}$ ($20.0\text{ cm}$)
    *   Width ($W$, lateral X-axis): $240.0\text{ mm}$ ($24.0\text{ cm}$)
    *   Height ($H$, vertical Z-axis): $350.0\text{ mm}$ ($35.0\text{ cm}$)
*   **Volume Calculation:**
    $$V = L \cdot W \cdot H = 20.0 \cdot 24.0 \cdot 35.0 = 16,800.0\text{ cm}^3 \approx \mathbf{16.80\text{ L}}$$
*   **Mass:** **15.0 kg** (includes gears, casing, lubrication pump)

### 4.2 Propshaft Extender
*   **Component Name:** Carbon-Fiber Extension Propshaft
*   **Design Milestones:** Milestones C, D, and E (bridges gap from firewall gearbox to pusher prop hub)
*   **Geometry Type:** Cylindrical (Tube Envelope)
*   **Individual Dimensions:**
    *   Diameter ($D$): $60.0\text{ mm}$ (Radius $R = 30.0\text{ mm}$ / $3.0\text{ cm}$)
    *   Length ($H$): $1,400.0\text{ mm}$ ($140.0\text{ cm}$)
*   **Volume Calculation:**
    $$V = \pi \cdot R^2 \cdot H = \pi \cdot 3.0^2 \cdot 140.0 \approx 3,958.4\text{ cm}^3 \approx \mathbf{3.96\text{ L}}$$
*   **Mass:** **4.5 kg** (high-modulus carbon tube with steel flex-couplings)

---

## 5. Pusher Propellers

High-mounted variable-pitch pusher propellers generate primary cruise thrust.

### 5.1 Milestone C Pusher Propeller
*   **Component Name:** 3-Blade Variable-Pitch Pusher Propeller (2.1m)
*   **Design Milestones:** Milestone C (I4 Hybrid - Baseline)
*   **Geometry Type:** Cylindrical (Rotor Disk Sweep Cylinder)
*   **Individual Dimensions:**
    *   Propeller Diameter ($D$): $2,100.0\text{ mm}$ (Radius $R = 1.05\text{ m}$ / $105.0\text{ cm}$)
    *   Axial Thickness/Envelope ($H$): $250.0\text{ mm}$ ($25.0\text{ cm}$)
*   **Volume Calculation (cowl envelope):**
    $$V = \pi \cdot R^2 \cdot H = \pi \cdot 105.0^2 \cdot 25.0 \approx 865,901.5\text{ cm}^3 \approx \mathbf{865.90\text{ L}}$$
*   **Mass:** **18.0 kg** (propeller assembly including pitch-control hub and blades)

### 5.2 Milestones D & E Pusher Propeller (Propeller Optimized)
*   **Component Name:** 3-Blade Variable-Pitch Pusher Propeller (2.28m)
*   **Design Milestones:** Milestones D, E, and F (oversized for lower RPM cruise optimization)
*   **Geometry Type:** Cylindrical
*   **Individual Dimensions:**
    *   Propeller Diameter ($D$): $2,280.0\text{ mm}$ (Radius $R = 1.14\text{ m}$ / $114.0\text{ cm}$)
    *   Axial Thickness/Envelope ($H$): $250.0\text{ mm}$ ($25.0\text{ cm}$)
*   **Volume Calculation:**
    $$V = \pi \cdot R^2 \cdot H = \pi \cdot 114.0^2 \cdot 25.0 \approx 1,020,707.9\text{ cm}^3 \approx \mathbf{1,020.71\text{ L}}$$
*   **Mass:** **20.0 kg** (propeller assembly including pitch-control hub and blades)

### 5.3 Milestone A Propeller (Subscale)
*   **Component Name:** 9x6 2-Blade Fixed-Pitch Propeller
*   **Design Milestones:** Milestone A (Subscale Proof-of-Concept)
*   **Geometry Type:** Cylindrical
*   **Individual Dimensions:**
    *   Diameter ($D$): $9.0\text{ inches}$ ($228.6\text{ mm}$ / Radius $R = 11.43\text{ cm}$)
    *   Axial Thickness ($H$): $20.0\text{ mm}$ ($2.0\text{ cm}$)
*   **Volume Calculation:**
    $$V = \pi \cdot R^2 \cdot H = \pi \cdot 11.43^2 \cdot 2.0 \approx 820.89\text{ cm}^3 \approx \mathbf{0.82\text{ L}}$$
*   **Mass:** **15.0 g** (0.015 kg)

---

## 6. Battery Packs

High-voltage battery packs act as electrical buffers, absorbing regen and supplying takeoff boost.

### 6.1 Milestone C & D Buffer Battery Pack (15.4 kWh)
*   **Component Name:** 550V Lithium-ion Buffer Battery Pack
*   **Design Milestones:** Milestones C and D
*   **Geometry Type:** Cuboid
*   **Individual Dimensions:**
    *   Length ($L$): $600.0\text{ mm}$ ($60.0\text{ cm}$)
    *   Width ($W$): $450.0\text{ mm}$ ($45.0\text{ cm}$)
    *   Height ($H$): $150.0\text{ mm}$ ($15.0\text{ cm}$)
*   **Volume Calculation:**
    $$V = L \cdot W \cdot H = 60.0 \cdot 45.0 \cdot 15.0 = 40,500.0\text{ cm}^3 \approx \mathbf{40.50\text{ L}}$$
*   **Mass:** **85.6 kg** (includes cells, battery management system, firewalls, and casing)

### 6.2 Milestone E & F Buffer Battery Pack (25.0 kWh)
*   **Component Name:** 550V Lithium-ion Buffer Battery Pack (Expanded)
*   **Design Milestones:** Milestones E and F
*   **Geometry Type:** Cuboid
*   **Individual Dimensions:**
    *   Length ($L$): $800.0\text{ mm}$ ($80.0\text{ cm}$)
    *   Width ($W$): $450.0\text{ mm}$ ($45.0\text{ cm}$)
    *   Height ($H$): $180.0\text{ mm}$ ($18.0\text{ cm}$)
*   **Volume Calculation:**
    $$V = L \cdot W \cdot H = 80.0 \cdot 45.0 \cdot 18.0 = 64,800.0\text{ cm}^3 \approx \mathbf{64.80\text{ L}}$$
*   **Mass:** **138.9 kg**

### 6.3 Milestone A Battery (Subscale)
*   **Component Name:** 4S 1500mAh 100C LiPo Pack
*   **Design Milestones:** Milestone A (Subscale Proof-of-Concept)
*   **Geometry Type:** Cuboid
*   **Individual Dimensions:**
    *   Length ($L$): $75.0\text{ mm}$ ($7.5\text{ cm}$)
    *   Width ($W$): $35.0\text{ mm}$ ($3.5\text{ cm}$)
    *   Height ($H$): $30.0\text{ mm}$ ($3.0\text{ cm}$)
*   **Volume Calculation:**
    $$V = L \cdot W \cdot H = 7.5 \cdot 3.5 \cdot 3.0 = 78.75\text{ cm}^3 \approx \mathbf{0.079\text{ L}}$$
*   **Mass:** **150.0 g** (0.150 kg)

---

## 7. Landing Gear Struts & Actuators

A conventional taildragger layout is implemented to save weight and clear the nose pitch control area.

### 7.1 Main Landing Gear (MLG) Shock Strut Assembly
*   **Component Name:** Retractable Oleo-Pneumatic (Air-Oil) Main Shock Strut
*   **Design Milestones:** Milestones C, D, E, and F (2 main struts attached forward of CG at Y = 1,700 mm)
*   **Geometry Type:** Cylindrical
*   **Individual Dimensions:**
    *   Outer Cylinder Diameter ($D$): $80.0\text{ mm}$ (Radius $R = 40.0\text{ mm}$ / $4.0\text{ cm}$)
    *   Strut Height ($H$, static): $600.0\text{ mm}$ ($60.0\text{ cm}$)
*   **Volume Calculation:**
    $$V = \pi \cdot R^2 \cdot H = \pi \cdot 4.0^2 \cdot 60.0 \approx 3,015.9\text{ cm}^3 \approx \mathbf{3.02\text{ L}}$$
*   **Mass:** **12.5 kg** per strut assembly (includes inner telescoping tube, piston, hydraulic oil chambers, and link joints; 25.0 kg total for the mains).

### 7.2 Retraction Linear Actuators
*   **Component Name:** High-Force Electro-Mechanical Retraction Actuator
*   **Design Milestones:** Milestones C, D, E, and F (mounted inboard inside fuselage wing-root fairing)
*   **Geometry Type:** Cylindrical Body
*   **Individual Dimensions:**
    *   Body Diameter ($D$): $50.0\text{ mm}$ (Radius $R = 25.0\text{ mm}$ / $2.5\text{ cm}$)
    *   Axial Length ($H$): $400.0\text{ mm}$ ($40.0\text{ cm}$) (Stroke range: $250.0\text{ mm}$)
*   **Volume Calculation:**
    $$V = \pi \cdot R^2 \cdot H = \pi \cdot 2.5^2 \cdot 40.0 \approx 785.4\text{ cm}^3 \approx \mathbf{0.79\text{ L}}$$
*   **Mass:** **3.5 kg** each (includes electric motor, ball-screw gears, and casing; 7.0 kg total).

### 7.3 Tail Landing Gear (TLG) Strut Assembly
*   **Component Name:** Fixed, Castering Tailwheel Strut and Casing
*   **Design Milestones:** Milestones C, D, E, and F (attached at Y = 6,800 mm, tailcone base)
*   **Geometry Type:** Cuboid Casing (aerodynamic fairing)
*   **Individual Dimensions:**
    *   Length ($L$): $220.0\text{ mm}$ ($22.0\text{ cm}$)
    *   Width ($W$): $80.0\text{ mm}$ ($8.0\text{ cm}$)
    *   Height ($H$): $150.0\text{ mm}$ ($15.0\text{ cm}$)
*   **Volume Calculation:**
    $$V = L \cdot W \cdot H = 22.0 \cdot 8.0 \cdot 15.0 = 2,640.0\text{ cm}^3 \approx \mathbf{2.64\text{ L}}$$
*   **Mass:** **4.5 kg** (assembly includes wheel, axle, and casing; saves 14.0 kg overall empty weight compared to tricycle steerable nose strut).

### 7.4 Milestone A Landing Gear Struts (Subscale)
*   **Component Name:** Fixed bent-wire struts (mains and nose/tail)
*   **Design Milestones:** Milestone A (Subscale Proof-of-Concept)
*   **Geometry Type:** Thin Cylinder
*   **Individual Dimensions:**
    *   Wire Diameter ($D$): $2.0\text{ mm}$ (Radius $R = 1.0\text{ mm}$ / $0.1\text{ cm}$)
    *   Strut Length ($H$, average): $78.0\text{ mm}$ ($7.8\text{ cm}$)
*   **Volume Calculation:**
    $$V = \pi \cdot R^2 \cdot H = \pi \cdot 0.1^2 \cdot 7.8 \approx 0.25\text{ cm}^3 \approx \mathbf{0.000245\text{ L}}$$
*   **Mass:** **10.0 g** (0.010 kg) per strut (mains + tail = ~30.0 g total)

---

## 8. Landing Gear Wheels & Tires

A single wheel is mounted per landing gear strut to optimize drag and structural weight.

### 8.1 Main Landing Gear (MLG) Tire & Wheel
*   **Component Name:** Standard 5.00-5 Aviation Tire and Wheel Assembly
*   **Design Milestones:** Milestones C, D, E, and F (mains)
*   **Geometry Type:** Cylindrical (Torus Envelope)
*   **Individual Dimensions:**
    *   Tire Outer Diameter ($D$): $350.0\text{ mm}$ (Radius $R = 175.0\text{ mm}$ / $17.5\text{ cm}$)
    *   Tire Width/Thickness ($H$): $125.0\text{ mm}$ ($12.5\text{ cm}$)
    *   Inner Hub Wheel Diameter: $127.0\text{ mm}$ ($5.0\text{ inches}$)
*   **Volume Calculation (cylinder envelope):**
    $$V = \pi \cdot R^2 \cdot H = \pi \cdot 17.5^2 \cdot 12.5 \approx 12,026.4\text{ cm}^3 \approx \mathbf{12.03\text{ L}}$$
*   **Mass:** **4.5 kg** per wheel assembly (includes tire, tube, aluminum hub, and braking disc; 9.0 kg total for both mains).

### 8.2 Tailwheel Tire & Assembly
*   **Component Name:** Standard Tailwheel Tire and Hub
*   **Design Milestones:** Milestones C, D, E, and F (tail)
*   **Geometry Type:** Cylindrical
*   **Individual Dimensions:**
    *   Outer Diameter ($D$): $150.0\text{ mm}$ (Radius $R = 75.0\text{ mm}$ / $7.5\text{ cm}$)
    *   Width ($H$): $50.0\text{ mm}$ ($5.0\text{ cm}$)
*   **Volume Calculation:**
    $$V = \pi \cdot R^2 \cdot H = \pi \cdot 7.5^2 \cdot 5.0 \approx 883.6\text{ cm}^3 \approx \mathbf{0.88\text{ L}}$$
*   **Mass:** **1.2 kg** (includes solid rubber tire and hub).

### 8.3 Milestone A MLG Wheels (Subscale)
*   **Component Name:** Lightweight micro foam main wheel
*   **Design Milestones:** Milestone A (Subscale Proof-of-Concept)
*   **Geometry Type:** Cylindrical
*   **Individual Dimensions:**
    *   Diameter ($D$): $48.0\text{ mm}$ (Radius $R = 24.0\text{ mm}$ / $2.4\text{ cm}$)
    *   Width ($H$): $13.0\text{ mm}$ ($1.3\text{ cm}$)
*   **Volume Calculation:**
    $$V = \pi \cdot R^2 \cdot H = \pi \cdot 2.4^2 \cdot 1.3 \approx 23.52\text{ cm}^3 \approx \mathbf{0.0235\text{ L}}$$
*   **Mass:** **8.0 g** (0.008 kg) per wheel (16.0 g total).

### 8.4 Milestone A Tailwheel (Subscale)
*   **Component Name:** Micro plastic tailwheel
*   **Design Milestones:** Milestone A (Subscale Proof-of-Concept)
*   **Geometry Type:** Cylindrical
*   **Individual Dimensions:**
    *   Diameter ($D$): $20.0\text{ mm}$ (Radius $R = 10.0\text{ mm}$ / $1.0\text{ cm}$)
    *   Width ($H$): $6.0\text{ mm}$ ($0.6\text{ cm}$)
*   **Volume Calculation:**
    $$V = \pi \cdot R^2 \cdot H = \pi \cdot 1.0^2 \cdot 0.6 \approx 1.88\text{ cm}^3 \approx \mathbf{0.0019\text{ L}}$$
*   **Mass:** **2.0 g** (0.002 kg)

---

## 9. Integrated Fuel Tanks (TPU Bladders)

FDM 3D-printed TPU bladders serve as leak-proof fuel cells integrated directly inside the carbon-fiber wing boxes during mold consolidation.

### 9.1 Milestone C & D Fuel Tanks
*   **Component Name:** FDM 3D-printed TPU Fuel Bladders (Left/Right)
*   **Design Milestones:** Milestones C and D
*   **Geometry Type:** Wing Box Cavity Conforming
*   **Total Capacity:** **$250\text{ kg}$** (Diesel / Jet-A1) $\approx$ **$298\text{ Liters}$** total fuel volume ($\approx 149\text{ L}$ per side, unpressurized wing spar cavity $X \in [\pm 0.80, \pm 1.60]\text{ m}$)
*   **Dry Mass:** **8.5 kg** (empty TPU group including fittings and vents; $0.8\text{ mm}$ wall thickness)

### 9.2 Milestone E Fuel Tanks
*   **Component Name:** FDM 3D-printed TPU Fuel Bladders (Expanded)
*   **Design Milestones:** Milestone E
*   **Geometry Type:** Wing Box Cavity Conforming
*   **Total Capacity:** **$450\text{ kg}$** $\approx$ **$536\text{ Liters}$** total fuel volume ($\approx 268\text{ L}$ per side)
*   **Dry Mass:** **12.0 kg** (empty TPU group)

### 9.3 Milestone F Fuel Tanks
*   **Component Name:** FDM 3D-printed TPU Fuel Bladders (Max Capacity)
*   **Design Milestones:** Milestone F
*   **Geometry Type:** Wing Box Cavity Conforming
*   **Total Capacity:** **$800\text{ kg}$** $\approx$ **$952\text{ Liters}$** total fuel volume ($\approx 476\text{ L}$ per side)
*   **Dry Mass:** **18.0 kg** (empty TPU group)
