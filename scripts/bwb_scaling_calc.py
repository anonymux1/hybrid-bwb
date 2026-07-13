# BWB Aircraft Sizing and Scaling Calculations for Milestones C, D, and E

def size_bwb(engine_name, max_power_kw, engine_mass_kg, fuel_mass_kg, payload_mass_kg, battery_capacity_kwh):
    # Constants
    L_over_D = 19.4       # Aerodynamic lift-to-drag ratio
    V_cruise = 61.1       # 220 km/h in m/s
    V_takeoff = 45.0      # Takeoff speed in m/s
    eta_prop_cruise = 0.82  # Propeller cruise efficiency
    eta_prop_takeoff = 0.70 # Takeoff propulsive efficiency
    T_over_W_takeoff = 0.24 # Required thrust-to-weight ratio for takeoff
    g = 9.81              # Gravity in m/s^2
    
    # Battery parameters
    battery_energy_density = 180.0 # Wh/kg (pack level)
    battery_mass_kg = battery_capacity_kwh * 1000.0 / battery_energy_density
    
    # Systems mass estimation (generator, cables, EDFs, landing gear, fuel system, avionics)
    # Sized proportionally to MTOW and engine power
    MTOW = 1000.0 # initial guess in kg
    for _ in range(100):
        # 1. Structural Mass (CFRP) - typically 25% of MTOW for BWB
        m_structure = 0.25 * MTOW
        
        # 2. Propulsion System Mass
        # Engine core + fluids + pusher prop/gearbox + generator + EDFs/ESCs/cables
        m_propulsion = engine_mass_kg + (0.20 * engine_mass_kg) + 50.0 + 35.0 # baseline components
        if max_power_kw > 300: # larger generator and cabling for V12
            m_propulsion += 40.0
            
        # 3. Battery Mass
        m_battery = battery_mass_kg
        
        # 4. Other Systems (landing gear, fuel system, avionics)
        # Landing gear is typically 4.5% of MTOW, fuel system 1.5% of MTOW, avionics 45 kg
        m_systems = (0.045 * MTOW) + (0.015 * MTOW) + 45.0
        
        # 5. Empty Weight
        OEW = m_structure + m_propulsion + m_battery + m_systems
        
        # 6. Calculated MTOW
        calc_MTOW = OEW + fuel_mass_kg + payload_mass_kg
        
        # Iteration step
        MTOW = 0.8 * MTOW + 0.2 * calc_MTOW
        
    # Check if power is sufficient for takeoff
    # Takeoff power required:
    W = MTOW * g
    T_req = T_over_W_takeoff * W
    P_prop_req = (T_req * V_takeoff) / 1000.0 # kW propulsive
    P_shaft_req = P_prop_req / eta_prop_takeoff # kW shaft required
    
    # Available takeoff power: Engine max power + Battery boost
    # Assume battery can provide 80 kW peak boost for takeoff
    P_avail_shaft = max_power_kw + 80.0
    power_margin = P_avail_shaft - P_shaft_req
    
    # Wing Sizing based on wing loading (typical 68 kg/m^2 for this class BWB)
    wing_loading = 68.0 # kg/m^2
    S_ref = MTOW / wing_loading
    # Aspect Ratio = 8.1
    wingspan = (8.1 * S_ref)**0.5
    
    # Cruise performance
    T_cruise = W / L_over_D
    P_prop_cruise = (T_cruise * V_cruise) / 1000.0 # kW propulsive
    P_shaft_cruise = P_prop_cruise / eta_prop_cruise # kW shaft
    # Fuel flow (BSFC = 210 g/kWh)
    fuel_flow = P_shaft_cruise * 0.210 # kg/h
    endurance = fuel_mass_kg / fuel_flow
    range_km = endurance * 220.0
    
    return {
        "MTOW": round(MTOW, 1),
        "OEW": round(OEW, 1),
        "Structure": round(m_structure, 1),
        "Propulsion": round(m_propulsion, 1),
        "Systems": round(m_systems, 1),
        "Battery": round(m_battery, 1),
        "WingArea": round(S_ref, 2),
        "Wingspan": round(wingspan, 2),
        "CruisePower": round(P_shaft_cruise, 1),
        "TakeoffPowerReq": round(P_shaft_req, 1),
        "TakeoffPowerAvail": round(P_avail_shaft, 1),
        "FuelFlow": round(fuel_flow, 1),
        "Endurance": round(endurance, 1),
        "Range": round(range_km, 1),
        "PowerMargin": round(power_margin, 1)
    }

if __name__ == "__main__":
    print("=== Sizing Analysis for BWB Milestones ===")
    
    print("\nMilestone C: Unmanned Drone (OM654 M - 198 kW, 110 kg)")
    res_c = size_bwb("Mercedes OM654 M", 198.0, 110.0, 250.0, 200.0, 15.4)
    for k, v in res_c.items():
        print(f"  {k}: {v}")
        
    print("\nMilestone D: Unmanned Drone (OM656 - 250 kW, 145 kg)")
    res_d = size_bwb("Mercedes OM656", 250.0, 145.0, 450.0, 400.0, 15.4)
    for k, v in res_d.items():
        print(f"  {k}: {v}")
        
    print("\nMilestone E: Unmanned Heavy Drone (RED V12 - 410 kW, 363 kg)")
    res_e = size_bwb("RED V12 Aerodiesel", 410.0, 363.0, 800.0, 800.0, 25.0)
    for k, v in res_e.items():
        print(f"  {k}: {v}")
