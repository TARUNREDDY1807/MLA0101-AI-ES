"""Task 1: PEAS description, and rational versus successful action."""
PEAS = {
 "Performance": ["safety","on-time delivery","correct recipient","low energy","low disturbance"],
 "Environment": ["corridors","lifts","pharmacy","lab","wards","ICU","people","other robots"],
 "Actuators": ["wheels","brakes","compartment latch","speaker","lights","wireless transmitter"],
 "Sensors": ["LiDAR","cameras","ultrasonic","wheel encoders","inertial unit","bumpers","RFID","battery sensor","network receiver"],
}

def score(delivered, seconds_late, risk, energy):
    """Performance measure for one delivery (weights are assumptions)."""
    base = 0 if not delivered else (40 if seconds_late > 0 else 100)
    return base - 10*risk - 0.5*energy - 0.5*seconds_late

def expected_score(outcomes):
    """outcomes: list of (probability, score)."""
    return sum(p*s for p, s in outcomes)

if __name__ == "__main__":
    for name, items in PEAS.items():
        print(f"{name}: {', '.join(items)}")
    # Illustrative choice: crowded shortcut with a 10% chance of a collision (-500) vs quiet route
    shortcut = [(0.9, score(True,0,1.4,9.3)), (0.1, -500)]
    quiet = [(1.0, score(True,0,0.8,11.9))]
    print(f"Expected score, shortcut: {expected_score(shortcut):.1f}")
    print(f"Expected score, quiet route: {expected_score(quiet):.1f}")
    print("Rational choice is the higher expected score, even if the shortcut often succeeds.")
