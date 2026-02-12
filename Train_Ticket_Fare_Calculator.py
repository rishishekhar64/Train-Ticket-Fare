def calculate_fare(distance, travel_class):
    base_fare = 2
    class_multiplier = {
        "economy": 1.0,
        "sleeper": 1.2,
        "ac": 1.5
    }

    travel_class = travel_class.lower()
    if travel_class not in class_multiplier:
        print("Invalid class! Defaulting to Economy.")
        travel_class = "economy"

    return distance * base_fare * class_multiplier[travel_class]

def train_main():
    print("--- Python Railways Fare Calculator ---")
    source = input("Source: ")
    destination = input("Destination: ")

    try:
        distance = int(input("Distance (km): "))
        if distance <= 0:
            print("Distance must be positive. Exiting.")
            return
    except ValueError:
        print("Invalid distance. Exiting.")
        return

    travel_class = input("Class (Economy/Sleeper/AC): ").lower()
    passenger = input("Passenger Type (Adult/Child/Senior): ").lower()

    total = calculate_fare(distance, travel_class)

    discount = 0
    if passenger == "child":
        discount = total * 0.50
    elif passenger == "senior":
        discount = total * 0.25

    final_fare = total - discount

    print(f"\n--- Fare Details ---")
    print(f"From: {source}  To: {destination}")
    print(f"Travel Class: {travel_class.capitalize()}")
    print(f"Total before discount = ₹{total:.2f}")
    print(f"Discount = ₹{discount:.2f}")
    print(f"Final Fare = ₹{final_fare:.2f}")
    print("Thank you for booking with Python Railways!")

# Run the program
train_main()
