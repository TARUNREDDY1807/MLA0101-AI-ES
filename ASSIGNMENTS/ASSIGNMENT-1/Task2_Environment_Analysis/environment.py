"""Task 2: environment classification, lift uncertainty and sensor delay."""
ENVIRONMENT = {
 "Observability": ("Partially observable", "cannot see round corners or inside lifts"),
 "Determinism": ("Stochastic", "people move unpredictably; lifts can fail"),
 "Episodes": ("Sequential", "current choices affect later deliveries"),
 "Change": ("Dynamic", "world changes while the robot decides"),
 "State and time": ("Continuous, modelled as discrete", "map nodes and corridor moves"),
 "Agents": ("Multi-agent", "other robots and people share the space"),
}

def expected_lift_time(p_available, ride=20, wait_ok=15, wait_fault=180):
    return ride + p_available*wait_ok + (1-p_available)*wait_fault

def distance_before_reaction(speed_m_s, delay_s):
    return speed_m_s*delay_s

if __name__ == "__main__":
    for prop, (kind, why) in ENVIRONMENT.items():
        print(f"{prop:15} {kind:34} {why}")
    for p in (0.9, 0.5):
        print(f"P(lift available)={p}: expected time {expected_lift_time(p):.1f} s")
    print(f"Distance moved during a 2 s delay at 1 m/s: {distance_before_reaction(1.0, 2):.1f} m")
