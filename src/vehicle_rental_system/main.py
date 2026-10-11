from rental_system import RentalError, RentalSystem
from datetime import date

import utils.transport
import utils.session
MENU = """
1. Upload a vehicle
2. Show available vehicles
3. Rent a vehicle
4. Return a vehicle
5. Show all vehicles
6. Delete a vehicle
7. Book a vehicle for later
0. Quit
"""

EXTRA_QUESTIONS = {
    "car": ("seats", "Number of seats: "),
    "bike": ("bike_type", "Bike type (road/mountain/electric): "),
    "truck": ("load_capacity", "Load capacity in tonnes: "),
}


def upload(system):
    kind = input("Type (car/bike/truck): ").strip().lower()
    print(f"The kind of vehicle is : {kind}")
    if kind not in EXTRA_QUESTIONS:
        raise RentalError("Type must be car, bike or truck.")
    details = { # properties that are going to be on every vehicle
        "make": input("Make: ").strip(),
        "model": input("Model: ").strip(),
        "year": input("Year: ").strip(),
        "registration": input("Registration: ").strip(),
        "daily_rate": input("Daily rate: ").strip(),
    }
    
    field, question = EXTRA_QUESTIONS[kind] #are vehicle specific details
    details[field] = input(question).strip()
    vehicle = system.add_vehicle(kind, **details)
    print(f"Added: {vehicle}")
    print(f"Vehicles available now: {system.available_count()}")


def show(vehicles):
    if not vehicles:
        print("Nothing to show.")
    for vehicle in vehicles:
        print(vehicle)


def main():
    system = RentalSystem()
    while True:
        print(MENU)
        choice = input("Choose an option: ").strip()
        try:
            if choice == "1":
                upload(system)
            elif choice == "2":
                show(system.available_vehicles())
            elif choice == "3":
                show(system.available_vehicles())
                vehicle_id = input("Vehicle id: ").strip()
                customer = input("Your name: ").strip()
                days = int(input("How many days? "))
                vehicle = system.rent(vehicle_id, customer)
                print(f"Rented: {vehicle}")
                print(f"Cost for {days} days: {vehicle.rental_cost(days):.2f}")
            elif choice == "4":
                vehicle = system.return_vehicle(input("Vehicle id: ").strip())
                print(f"Returned: {vehicle}")
            elif choice == "5":
                show(system.vehicles)
            elif choice == "6":
                show(system.vehicles)
                system.delete(input("Vehicle id: ").strip())
                print("Deleted.")
            elif choice == "7":
                show(system.vehicles)
                vehicle_id = input("Vehicle id: ").strip()
                customer = input("Your name: ").strip()
                start = date.fromisoformat(input("Start date (YYYY-MM-DD): ").strip())
                system.book(vehicle_id, customer, start)
                print(f"Booked for {customer} from {start}.")
            elif choice == "0":
                break
            else:
                print("Please choose a number from the menu.")

        except (RentalError, ValueError) as error:
            print(f"Error: {error}")

    
if __name__ == "__main__":
    main()