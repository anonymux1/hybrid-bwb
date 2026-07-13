# Hybrid BWB & eVTOL Design Variants Summary

This document organizes and summarizes the primary aircraft design variants explored under the Hybrid Blended Wing Body (BWB) project. These variants represent two distinct conceptual pathways: a highly efficient fixed-wing BWB cargo platform and a box-wing tiltrotor eVTOL bicopter.

---

## Variant 1: Fixed-Wing Hybrid Blended Wing Body (BWB)
This is the primary fixed-wing configuration. It integrates the cabin and wings into a single lifting surface, utilizing a rear pusher propeller for cruise thrust and distributed electric ducted fans (EDFs) for boundary layer ingestion (BLI) and yaw control.

### Configurations by Engine Option
1.  **Milestone C (OM654 M / Jayem Engine):**
    *   *Sizing:* MTOW = $1,155.9\text{ kg}$, Wingspan = $11.73\text{ m}$, Area = $17.0\text{ m}^2$.
    *   *Propulsion:* Converted $198\text{ kW}$ Mercedes OM654 M (or Jayem $134 - 164\text{ kW}$) + $15.4\text{ kWh}$ battery pack.
    *   *Capacity:* $200\text{ kg}$ payload, $250\text{ kg}$ fuel.
    *   *Range:* $\sim 6,013\text{ km}$ at $220\text{ km/h}$.
2.  **Milestone D (OM656 Engine):**
    *   *Sizing:* MTOW = $1,796.5\text{ kg}$, Wingspan = $14.63\text{ m}$, Area = $26.42\text{ m}^2$.
    *   *Propulsion:* Converted $250\text{ kW}$ Mercedes OM656 + $15.4\text{ kWh}$ battery pack.
    *   *Capacity:* $400\text{ kg}$ payload, $450\text{ kg}$ fuel.
    *   *Range:* $\sim 6,964\text{ km}$ at $220\text{ km/h}$.
3.  **Milestone E (RED V12 Engine):**
    *   *Sizing:* MTOW = $3,397.8\text{ kg}$, Wingspan = $20.12\text{ m}$, Area = $49.97\text{ m}^2$.
    *   *Propulsion:* RED A03 V12 $410\text{ kW}$ + $25.0\text{ kWh}$ battery pack (providing $110\text{ kW}$ takeoff boost).
    *   *Capacity:* $800\text{ kg}$ payload, $800\text{ kg}$ fuel.
    *   *Range:* $\sim 6,546\text{ km}$ at $220\text{ km/h}$.

---

## Variant 2: Box-Wing Hybrid Tiltrotor eVTOL (Bicopter)
An alternative Vertical Take-Off and Landing (eVTOL) layout designed to combine the vertical takeoff capability of a helicopter with the high-speed cruise efficiency of a box-wing turboprop.

### Configurations by Payload Class
1.  **Medium Cargo Class (1,250 kg MTOW):**
    *   *Propulsion:* 2x wingtip-mounted $750\text{ kW}$ peak YASA axial-flux electric motors + centerline-mounted OM656 diesel generator ($250\text{ kW}$ continuous) + $41.7\text{ kWh}$ buffer battery pack.
    *   *Structure:* Closed box-wing (PrandtlPlane) layout (swept-back front wing, swept-forward rear wing joined at the tips by vertical fins) to react high tilting rotor loads as axial forces.
    *   *Hover Power:* Sized to achieve $1.2\text{ kW/kg}$ hover power-to-weight ratio.
2.  **Heavy-Lift Coaxial Class (2,500 kg MTOW):**
    *   *Propulsion:* 4x YASA axial-flux motors arranged in a coaxial dual-motor wingtip configuration (2 motors per nacelle, driving counter-rotating rotors). Powered by a larger battery/generator combination.
    *   *Structure:* Scaled-up CFRP box-wing structure with bending-torsion coupling in the composite layup to prevent torsional divergence of the swept-forward rear wing under heavy aerodynamic load.
