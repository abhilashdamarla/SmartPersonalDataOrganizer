import json
import os

# File name
FILE = "data.json"

# ------------------ Load Data ------------------
def load_data():
    if os.path.exists(FILE):
        with open(FILE, "r") as f:
            return json.load(f)
    return []

# ------------------ Save Data ------------------
def save_data(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)

# ------------------ Add Record ------------------
def add_record(data):
    name = input("Enter Name: ")
    age = input("Enter Age: ")
    phone = input("Enter Phone: ")
    email = input("Enter Email: ")
    city = input("Enter City: ")

    record = {
        "name": name,
        "age": age,
        "phone": phone,
        "email": email,
        "city": city
    }

    data.append(record)
    save_data(data)
    print("Record Added!\n")

# ------------------ Display Records ------------------
def display_records(data):
    if not data:
        print("No records found!\n")
        return

    print("\n--- All Records ---")
    for i, r in enumerate(data, start=1):
        print(f"{i}. {r['name']} | {r['age']} | {r['phone']} | {r['email']} | {r['city']}")
    print()

# ------------------ Search Record ------------------
def search_record(data):
    name = input("Enter name to search: ").lower()
    found = False

    for r in data:
        if name in r["name"].lower():
            print(f"{r['name']} | {r['age']} | {r['phone']} | {r['email']} | {r['city']}")
            found = True

    if not found:
        print("Record not found!\n")

# ------------------ Delete Record ------------------
def delete_record(data):
    name = input("Enter name to delete: ").lower()
    new_data = [r for r in data if r["name"].lower() != name]

    if len(new_data) == len(data):
        print("Record not found!\n")
    else:
        save_data(new_data)
        print("Record deleted!\n")

    return new_data

# ------------------ Main Menu ------------------
def main():
    data = load_data()

    while True:
        print("===== SPDO MENU =====")
        print("1. Add Record")
        print("2. Display Records")
        print("3. Search Record")
        print("4. Delete Record")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_record(data)
        elif choice == "2":
            display_records(data)
        elif choice == "3":
            search_record(data)
        elif choice == "4":
            data = delete_record(data)
        elif choice == "5":
            print("Thank you!")
            break
        else:
            print("Invalid choice!\n")

# Run program
main()