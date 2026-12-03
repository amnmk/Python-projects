import math


def get_float_input(prompt):
    """Helper function to safely get numeric input from the user."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("❌ Invalid input! Please enter a number.")


def get_gravity():
    """Asks the user what value of gravity they prefer to use."""
    print("\n--- Gravity Configuration ---")
    print("1) Use standard g = 9.8 m/s²")
    print("2) Use textbook g = 10.0 m/s²")
    choice = input("Select gravity option (1 or 2): ").strip()
    return 10.0 if choice == "2" else 9.8


def conical_pendulum(g):
    print("\n--- Conical Pendulum Solver ---")
    length = get_float_input("Enter string length (meters): ")
    angle_deg = get_float_input(
        "Enter angle with the vertical (degrees): "
    )

    angle_rad = math.radians(angle_deg)
    radius = length * math.sin(angle_rad)  # Geometry triangle

    # v = sqrt(r * g * tan(theta))
    speed = math.sqrt(radius * g * math.tan(angle_rad))

    print(f"\n✅ Results:")
    print(f"  • Radius of circular path: {radius:.3f} meters")
    print(f"  • Linear Speed (v): {speed:.3f} m/s")


def flexible_banked_road(g):
    print("\n--- 🛣️ Flexible Banked Road Solver ---")
    print("What are you trying to find?")
    print("1) Missing Speed (v)  -> [You know Radius & Angle]")
    print("2) Missing Radius (r) -> [You know Speed & Angle]")
    print("3) Missing Angle (θ)  -> [You know Speed & Radius]")
    
    choice = input("Select option (1-3): ").strip()
    
    if choice == "1":
        # Find v
        r = get_float_input("Enter curve radius (meters): ")
        angle_deg = get_float_input("Enter banking angle (degrees): ")
        
        angle_rad = math.radians(angle_deg)
        v = math.sqrt(r * g * math.tan(angle_rad))
        print(f"\n✅ Maximum safe speed (v): {v:.2f} m/s")
        
    elif choice == "2":
        # Find r
        v = get_float_input("Enter target speed (m/s): ")
        angle_deg = get_float_input("Enter banking angle (degrees): ")
        
        angle_rad = math.radians(angle_deg)
        r = (v ** 2) / (g * math.tan(angle_rad))
        print(f"\n✅ Required track radius (r): {r:.2f} meters")
        
    elif choice == "3":
        # Find theta using inverse tangent (atan)
        v = get_float_input("Enter design speed (m/s): ")
        r = get_float_input("Enter track radius (meters): ")
        
        # tan(theta) = v^2 / (r * g)
        tan_theta = (v ** 2) / (r * g)
        angle_rad = math.atan(tan_theta)
        angle_deg = math.degrees(angle_rad)
        
        print(f"\n✅ Required banking angle (θ): {angle_deg:.2f}°")
    else:
        print("❌ Invalid selection.")


def unbanked_friction_turn(g):
    print("\n--- Unbanked Flat Turn (Friction Only) ---")
    radius = get_float_input("Enter curve radius (meters): ")
    mu_s = get_float_input("Enter coefficient of static friction (μs): ")

    # v = sqrt(μs * g * r)
    v = math.sqrt(mu_s * g * radius)
    print(f"\n✅ Maximum speed before skidding: {v:.2f} m/s")


def earth_rotation_calculator():
    print("\n--- Earth Rotation Tracker ---")
    hours = get_float_input("Enter time elapsed (hours): ")
    radius = 6.4e6  # 6.4 * 10^6 meters

    # Earth angular velocity ω = 2π / 86400 seconds
    w = (2 * math.pi) / 86400

    # a) Angle swept in radians
    time_seconds = hours * 3600
    angle_rad = w * time_seconds

    # b) Linear speed at the equator (v = r * w)
    v_equator = radius * w

    # c) Centripetal acceleration (ac = w^2 * r)
    ac_equator = (w**2) * radius

    print(f"\n✅ Results for {hours} hours:")
    print(f"  • Angle turned: {angle_rad:.4f} radians")
    print(f"  • Equator Linear Speed: {v_equator:.2f} m/s")
    print(f"  • Equator Radial Acceleration: {ac_equator:.4f} m/s²")


def main():
    print("====================================")
    print("Welcome to the Rotational Mechanics Script!")
    print("====================================")

    g = get_gravity()

    while True:
        print("\n🔢 SELECT CALCULATION'R MODE:")
        print("1) Conical Pendulum (Find Speed)")
        print("2) Flexible Banked Turning Track")
        print("3) Flat Turning Track (Friction Limit)")
        print("4) Earth Planetary Rotation Stats")
        print("5) Change Gravity Value")
        print("6) Exit Program")

        mode = input("Enter choice (1-6): ").strip()

        if mode == "1":
            conical_pendulum(g)
        elif mode == "2":
            flexible_banked_road(g)
        elif mode == "3":
            unbanked_friction_turn(g)
        elif mode == "4":
            earth_rotation_calculator()
        elif mode == "5":
            g = get_gravity()
        elif mode == "6":
            print("\nGoodbye!")
            break
        else:
            print("❌ Invalid mode choice. Please choose 1-6.")
        print("\n" + "=" * 40)


if __name__ == "__main__":
    main()

#code by: @amn.mk on GitHub
