from bmi_record import BMIRecord
from bmi_manager import BMIManager

# Main entry: user interaction and menu system
def show_menu():
    print("\n===== BMI Calculator System =====")
    print("1. Add a new BMI record")
    print("2. View all records")
    print("3. Find a record by name")
    print("4. Remove a record by name")
    print("5. Edit a record by name")
    print("0. Exit")

# UI function: handle add record input and validation
def add_record_ui(manager: BMIManager):
    print("\n--- Add New Record ---")
    name = input("Enter name: ")
    try:
        height = float(input("Enter height (meters): "))
        weight = float(input("Enter weight (kilograms): "))
        new_record = BMIRecord(name, height, weight)
        manager.add_record(new_record)
        print("Record added successfully!")
    except ValueError as e:
        print(f"[ERROR] {e}")

# UI function: show all records
def view_all_ui(manager: BMIManager):
    manager.display_all()

# UI function: search record by name
def find_record_ui(manager: BMIManager):
    print("\n--- Find Record ---")
    name = input("Enter name to find: ")
    result = manager.find_by_name(name)
    if result:
        print(f"Found: {result}")
    else:
        print(f"No record named '{name}' found.")

# UI function: delete record by name
def remove_record_ui(manager: BMIManager):
    print("\n--- Remove Record ---")
    name = input("Enter name to remove: ")
    if manager.remove_record(name):
        print(f"'{name}' removed successfully.")
    else:
        print(f"'{name}' not found - nothing removed.")


# UI function: edit an existing record
def edit_record_ui(manager: BMIManager):
    print("\n--- Edit Record ---")
    name = input("Enter the name of the record to edit: ")
    if not manager.find_by_name(name):
        print(f"No record named '{name}' found.")
        return

    print("Leave input blank to keep the original value.")
    new_name = input("Enter new name: ")
    new_height_str = input("Enter new height (meters): ")
    new_weight_str = input("Enter new weight (kilograms): ")

    try:
        new_height = float(new_height_str) if new_height_str.strip() else None
        new_weight = float(new_weight_str) if new_weight_str.strip() else None
        new_name = new_name if new_name.strip() else None

        manager.edit_record(name, new_height, new_weight, new_name)
        print("Record updated successfully!")
    except ValueError as e:
        print(f"[ERROR] {e}")

# Main loop: keep menu running until user chooses exit
def main():
    manager = BMIManager("BMI Record Manager")
    running = True
    while running:
        show_menu()
        choice = input("Please enter your choice: ")
        if choice == "1":
            add_record_ui(manager)
        elif choice == "2":
            view_all_ui(manager)
        elif choice == "3":
            find_record_ui(manager)
        elif choice == "4":
            remove_record_ui(manager)
        elif choice == "5":
            edit_record_ui(manager)
        elif choice == "0":
            print("Exiting system...")
            running = False
        else:
            print("Invalid option, please try again.")

if __name__ == "__main__":
    main()
