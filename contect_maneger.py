# ==========================================
# Contacts Manager
# Name: rajveer singh
# Description:
# A simple contact management system using
# dictionaries, JSON files, and CSV export.
# by developers arena
# ==========================================

import json
import csv
import os

FILE_NAME = "contacts.json"

# Main contacts dictionary
contacts = {}


# -----------------------------
# Validation Functions
# -----------------------------

def validate_phone(phone):
    return phone.isdigit() and len(phone) == 10


def validate_email(email):
    return "@" in email and "." in email


# -----------------------------
# CRUD FUNCTIONS
# -----------------------------

def add_contact():

    name = input("Enter Name: ").title()

    if name in contacts:
        print("Contact already exists.")
        return

    phone = input("Enter Phone Number: ")

    if not validate_phone(phone):
        print("Invalid phone number.")
        return

    email = input("Enter Email: ")

    if not validate_email(email):
        print("Invalid email.")
        return

    address = input("Enter Address: ")
    group = input("Enter Group (Family/Friend/Work): ")

    contacts[name] = {
        "phone": phone,
        "email": email,
        "address": address,
        "group": group
    }

    print("Contact added successfully.")


def search_contact():

    keyword = input("Enter name to search: ").lower()

    found = False

    for name, details in contacts.items():

        if keyword in name.lower():

            print("\n----------------------")
            print("Name    :", name)
            print("Phone   :", details["phone"])
            print("Email   :", details["email"])
            print("Address :", details["address"])
            print("Group   :", details["group"])
            print("----------------------")

            found = True

    if not found:
        print("No matching contact found.")


def search_by_phone():

    phone = input("Enter phone number: ")

    for name, details in contacts.items():

        if details["phone"] == phone:

            print("\nContact Found")
            print("Name:", name)
            print("Email:", details["email"])
            return

    print("Contact not found.")


def update_contact():

    name = input("Enter contact name to update: ").title()

    if name not in contacts:
        print("Contact not found.")
        return

    print("Leave blank to keep old value")

    phone = input("New Phone: ")
    email = input("New Email: ")
    address = input("New Address: ")
    group = input("New Group: ")

    if phone:
        if validate_phone(phone):
            contacts[name]["phone"] = phone
        else:
            print("Invalid phone number.")

    if email:
        if validate_email(email):
            contacts[name]["email"] = email
        else:
            print("Invalid email.")

    if address:
        contacts[name]["address"] = address

    if group:
        contacts[name]["group"] = group

    print("Contact updated successfully.")


def delete_contact():

    name = input("Enter contact name to delete: ").title()

    if name not in contacts:
        print("Contact not found.")
        return

    confirm = input("Are you sure? (yes/no): ")

    if confirm.lower() == "yes":
        del contacts[name]
        print("Contact deleted.")
    else:
        print("Deletion cancelled.")


def display_all():

    if len(contacts) == 0:
        print("No contacts available.")
        return

    print("\n========== CONTACT LIST ==========")

    for name, details in contacts.items():

        print(f"\nName    : {name}")
        print(f"Phone   : {details['phone']}")
        print(f"Email   : {details['email']}")
        print(f"Address : {details['address']}")
        print(f"Group   : {details['group']}")


# -----------------------------
# FILE OPERATIONS
# -----------------------------

def save_to_file():

    with open(FILE_NAME, "w") as file:
        json.dump(contacts, file, indent=4)

    print("Contacts saved successfully.")


def load_from_file():

    global contacts

    if os.path.exists(FILE_NAME):

        with open(FILE_NAME, "r") as file:
            contacts = json.load(file)


def create_backup():

    with open("contacts_backup.json", "w") as file:
        json.dump(contacts, file, indent=4)

    print("Backup created.")


# -----------------------------
# EXPORT CSV
# -----------------------------

def export_csv():

    with open("contacts.csv", "w", newline="") as file:

        writer = csv.writer(file)

        writer.writerow(
            ["Name", "Phone", "Email", "Address", "Group"]
        )

        for name, details in contacts.items():

            writer.writerow([
                name,
                details["phone"],
                details["email"],
                details["address"],
                details["group"]
            ])

    print("Contacts exported to contacts.csv")


# -----------------------------
# STATISTICS
# -----------------------------

def statistics():

    print("\n===== STATISTICS =====")

    print("Total Contacts:", len(contacts))

    groups = {}

    for details in contacts.values():

        group = details["group"]

        groups[group] = groups.get(group, 0) + 1

    print("\nContacts by Group")

    for group, count in groups.items():
        print(group, ":", count)


# -----------------------------
# MENU
# -----------------------------

def menu():

    load_from_file()

    while True:

        print("\n========== CONTACT MANAGER ==========")
        print("1. Add Contact")
        print("2. Search Contact")
        print("3. Update Contact")
        print("4. Delete Contact")
        print("5. Display All Contacts")
        print("6. Search by Phone")
        print("7. Save Contacts")
        print("8. Create Backup")
        print("9. Export CSV")
        print("10. Statistics")
        print("11. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_contact()

        elif choice == "2":
            search_contact()

        elif choice == "3":
            update_contact()

        elif choice == "4":
            delete_contact()

        elif choice == "5":
            display_all()

        elif choice == "6":
            search_by_phone()

        elif choice == "7":
            save_to_file()

        elif choice == "8":
            create_backup()

        elif choice == "9":
            export_csv()

        elif choice == "10":
            statistics()

        elif choice == "11":
            save_to_file()
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Try again.")


# -----------------------------
# MAIN PROGRAM
# -----------------------------

menu()
