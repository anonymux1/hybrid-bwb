def calculate_takeoff():
    # Sizing for Milestone D: MTOW = 1796.5 kg (Hybrid) vs 1630.9 kg (Pure ICE)
    MTOW_hybrid = 1796.5
    MTOW_pure = 1630.9
    g = 9.81
    S_ref = 32.12 # m^2
    rho = 1.225 # kg/m^3 (sea level)
    
    # 1. Takeoff Speed (V_TO) calculation:
    # V_TO = sqrt(2 * W / (rho * S * CL_max)) * 1.1 (10% safety margin)
    
    # Configuration 1: Pure ICE (No blown flaps, baseline flaps)
    CL_max_pure = 1.3
    W_pure = MTOW_pure * g
    V_stall_pure = ( (2 * W_pure) / (rho * S_ref * CL_max_pure) )**0.5
    V_TO_pure = 1.1 * V_stall_pure
    
    # Configuration 2: Hybrid Distributed Propulsion (Blown flaps active via EDFs)
    # The high-velocity jet from the EDFs flows over the flaps, increasing CL_max to 2.2
    CL_max_hybrid = 2.2
    W_hybrid = MTOW_hybrid * g
    V_stall_hybrid = ( (2 * W_hybrid) / (rho * S_ref * CL_max_hybrid) )**0.5
    V_TO_hybrid = 1.1 * V_stall_hybrid
    
    # 2. Takeoff Distance (S_TO) estimation:
    # S_TO = (1.44 * W^2) / (g * rho * S * CL_max * T_avg)
    # T_avg is approximately 0.75 * T_takeoff
    
    # Takeoff thrust:
    # Pure ICE: OM656 max power = 250 kW. Takeoff thrust at average speed ~30 m/s:
    # T = P * eta / V = 250,000 * 0.70 / 30 = 5833 N. Let's use average T_TO = 3200 N.
    T_avg_pure = 3200.0
    
    # Hybrid: OM656 (250 kW) + Battery Boost (80 kW) = 330 kW total.
    # Takeoff thrust at average speed: T = 330,000 * 0.70 / 30 = 7700 N. Let's use average T_TO = 4600 N.
    T_avg_hybrid = 4600.0
    
    S_TO_pure = (1.44 * W_pure**2) / (g * rho * S_ref * CL_max_pure * T_avg_pure)
    S_TO_hybrid = (1.44 * W_hybrid**2) / (g * rho * S_ref * CL_max_hybrid * T_avg_hybrid)
    
    print("=== Takeoff Sizing & Performance Comparison ===")
    print("\n1. Pure ICE Configuration (Direct Drive, No Blown Flaps):")
    print(f"   Takeoff Weight: {W_pure:.1f} N ({MTOW_pure:.1f} kg)")
    print(f"   Maximum Lift Coefficient (CL_max): {CL_max_pure:.2f}")
    print(f"   Takeoff Stall Speed (V_stall): {V_stall_pure:.2f} m/s ({V_stall_pure * 3.6:.1f} km/h)")
    print(f"   Takeoff Speed (1.1 * V_stall): {V_TO_pure:.2f} m/s ({V_TO_pure * 3.6:.1f} km/h)")
    print(f"   Average Takeoff Thrust: {T_avg_pure:.1f} N")
    print(f"   Estimated Takeoff Ground Roll: {S_TO_pure:.1f} m")
    
    print("\n2. Hybrid Distributed Propulsion Configuration (Blown Flaps Active):")
    print(f"   Takeoff Weight: {W_hybrid:.1f} N ({MTOW_hybrid:.1f} kg)")
    print(f"   Maximum Lift Coefficient (CL_max): {CL_max_hybrid:.2f}")
    print(f"   Takeoff Stall Speed (V_stall): {V_stall_hybrid:.2f} m/s ({V_stall_hybrid * 3.6:.1f} km/h)")
    print(f"   Takeoff Speed (1.1 * V_stall): {V_TO_hybrid:.2f} m/s ({V_TO_hybrid * 3.6:.1f} km/h)")
    print(f"   Average Takeoff Thrust: {T_avg_hybrid:.1f} N")
    print(f"   Estimated Takeoff Ground Roll: {S_TO_hybrid:.1f} m")
    
    dist_savings = S_TO_pure - S_TO_hybrid
    dist_savings_pct = (dist_savings / S_TO_pure) * 100.0
    print(f"\nTakeoff Performance Comparison:")
    print(f"   Takeoff speed reduction: {V_TO_pure - V_TO_hybrid:.2f} m/s ({((V_TO_pure - V_TO_hybrid)/V_TO_pure)*100:.1f}%)")
    print(f"   Ground roll reduction: {dist_savings:.1f} m ({dist_savings_pct:+.2f}% savings)")

if __name__ == "__main__":
    calculate_takeoff()
