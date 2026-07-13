def run_trade_study():
    # Baseline Milestone D Parameters
    MTOW_base = 1796.5 # kg
    g = 9.81
    V_cruise = 61.1 # m/s (220 km/h)
    eta_prop_direct = 0.82 # direct ICE to propeller efficiency
    BSFC = 0.210 # kg/kWh (Mercedes OM656 diesel)
    fuel_mass = 450.0 # kg
    range_speed = 220.0 # km/h
    
    # -------------------------------------------------------------------------
    # Configuration 1: Pure ICE Pusher (No EDFs, No Battery, No Generator)
    # -------------------------------------------------------------------------
    # Savings:
    # - Battery: -85.6 kg
    # - Generator: -35.0 kg
    # - EDFs + ESCs: -25.0 kg
    # - Cables + Cooling: -20.0 kg
    # Total mass savings: 165.6 kg
    MTOW_pure = MTOW_base - 165.6
    L_over_D_pure = 19.4 # baseline L/D without BLI
    
    W_pure = MTOW_pure * g
    T_cruise_pure = W_pure / L_over_D_pure
    P_prop_pure = (T_cruise_pure * V_cruise) / 1000.0 # kW propulsive
    P_shaft_pure = P_prop_pure / eta_prop_direct # kW shaft
    
    fuel_flow_pure = P_shaft_pure * BSFC # kg/h
    endurance_pure = fuel_mass / fuel_flow_pure # hours
    range_pure = endurance_pure * range_speed # km
    
    # -------------------------------------------------------------------------
    # Configuration 2: Hybrid Distributed Propulsion (6 EDFs along TE, BLI Active)
    # -------------------------------------------------------------------------
    # Benefits:
    # - BLI reduces profile drag, increasing L/D by 10% -> L/D = 21.34
    # - Blown flaps allow lower takeoff speed (lower structural loads on landing gear)
    # Penalties:
    # - Extra OEW: +165.6 kg (Battery, Generator, EDFs, cables)
    # - Electrical transmission efficiency:
    #   eta_elec = eta_gen (0.95) * eta_wire (0.98) * eta_esc_motor (0.90) * eta_edf_prop (0.70) = 0.586
    # Cruise Power Split:
    # - 75% of thrust provided by central ICE pusher prop (direct drive, eta = 0.82)
    # - 25% of thrust provided by distributed EDFs (electrical path, eta = 0.586)
    
    L_over_D_hybrid = 19.4 * 1.10 # 21.34
    MTOW_hybrid = MTOW_base
    W_hybrid = MTOW_hybrid * g
    T_cruise_hybrid = W_hybrid / L_over_D_hybrid
    
    # Thrust split
    T_direct = 0.75 * T_cruise_hybrid
    T_edf = 0.25 * T_cruise_hybrid
    
    # Propulsive power
    P_prop_direct = (T_direct * V_cruise) / 1000.0 # kW
    P_prop_edf = (T_edf * V_cruise) / 1000.0 # kW
    
    # Shaft power from engine
    # Direct path shaft power:
    P_shaft_direct = P_prop_direct / eta_prop_direct
    # Electrical path shaft power (ICE runs generator to power EDFs):
    P_shaft_edf = P_prop_edf / 0.586
    
    P_shaft_hybrid_total = P_shaft_direct + P_shaft_edf
    
    fuel_flow_hybrid = P_shaft_hybrid_total * BSFC # kg/h
    endurance_hybrid = fuel_mass / fuel_flow_hybrid # hours
    range_hybrid = endurance_hybrid * range_speed # km
    
    # -------------------------------------------------------------------------
    # Print Results
    # -------------------------------------------------------------------------
    print("=== Hybrid Distributed Propulsion Trade Study ===")
    print("\n1. Pure ICE Pusher Configuration (Direct Drive, No BLI):")
    print(f"   MTOW: {MTOW_pure:.1f} kg")
    print(f"   L/D: {L_over_D_pure:.1f}")
    print(f"   Required Cruise Thrust: {T_cruise_pure:.1f} N")
    print(f"   Cruise Shaft Power: {P_shaft_pure:.1f} kW")
    print(f"   Fuel Flow Rate: {fuel_flow_pure:.2f} kg/h")
    print(f"   Cruise Endurance: {endurance_pure:.1f} hours")
    print(f"   Cruise Range: {range_pure:.1f} km")
    
    print("\n2. Hybrid Distributed Propulsion Configuration (BLI Active):")
    print(f"   MTOW: {MTOW_hybrid:.1f} kg")
    print(f"   L/D: {L_over_D_hybrid:.2f}")
    print(f"   Required Cruise Thrust: {T_cruise_hybrid:.1f} N")
    print(f"   ICE Direct Shaft Power: {P_shaft_direct:.1f} kW")
    print(f"   ICE Electrical Shaft Power (for EDFs): {P_shaft_edf:.1f} kW")
    print(f"   Total Cruise Shaft Power: {P_shaft_hybrid_total:.1f} kW")
    print(f"   Fuel Flow Rate: {fuel_flow_hybrid:.2f} kg/h")
    print(f"   Cruise Endurance: {endurance_hybrid:.1f} hours")
    print(f"   Cruise Range: {range_hybrid:.1f} km")
    
    # Net comparison
    range_diff = range_hybrid - range_pure
    range_diff_pct = (range_diff / range_pure) * 100.0
    print(f"\nNet Performance Comparison:")
    print(f"   Range difference: {range_diff:.1f} km ({range_diff_pct:+.2f}%)")
    
    if range_diff > 0:
        print("   Conclusion: The 10% BLI aerodynamic drag reduction offsets the weight and transmission efficiency penalties.")
    else:
        print("   Conclusion: The transmission efficiency penalty (58.6% vs 82%) and weight penalty offset the BLI aerodynamic benefits.")

if __name__ == "__main__":
    run_trade_study()
