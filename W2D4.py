"""Week 2 Day 4 exercises."""
"""With the growing number of events being handled by "Stellar Events", the team often finds it challenging to keep track of each vendor's contact details. Misplaced contact information or double bookings due to miscommunication often results in losses and a hit to the company's reputation. To streamline this process and avoid such pitfalls, there's a need for a basic digital solution to manage all vendor contacts.

You have been approached to develop a basic Contact Book application that helps manage vendor contacts efficiently. Using this tool “Stellar Events” must be able to perform followings:

Add New Vendor Details: Onboard new vendors, their contact details must be easily added to the system. This includes their name (or company name), phone number, and email address.
Access Vendor Information Quickly: For ongoing projects, team members must quickly access specific vendor details with a simple search.
Remove Vendors: If a vendor goes out of business or if there's a decision to cease collaboration due to quality issues, their details must be swiftly removed from the system.
Update Vendors: Vendor details must be able to be updated to provide relevant updated information.
Add Extra Vendor Details: Give the ability for the users to add extra details they may need from Vendors (e.g. Vendor categories)
Simple Menu: Add a simple terminal menu that allows you to select which operations you want to perform when using the application.
 

IMPORTANT - PLEASE INCLUDE

The use of comments
Proper naming conventions
OOPs concepts
The use of appropriate data structures
Correct flow of code"""

from define import clear

class ContactBook:
    def __init__(self):
        self.contacts = {}

    def add(self, name, phone, email):
        # Add new vendor to contact book.
        self.contacts[name] = {
            "Phone": phone,
            "Email": email,
        }
        print(f"Vendor '{name}' added successfully.")

    def get(self, name):
        # Retrieve vendor details by name.
        vendor = self.contacts.get(name)
        if vendor:
            return vendor
        else:
            print(f"Vendor '{name}' not found.")
            return None

    def remove(self, name):
        # Remove a vendor from the contact book.
        if name in self.contacts:
            del self.contacts[name]
            print(f"Vendor '{name}' removed successfully.")
        else:
            print(f"Vendor '{name}' not found.")

    def update(self, name, **updated_details):
        # Update vendor details.
        if name in self.contacts:
            self.contacts[name].update(updated_details)
            print(f"Vendor '{name}' updated successfully.")
        else:
            print(f"Vendor '{name}' not found.")

    def menu(self):
        # Display the menu for user interaction.
        clear()
        while True:
            print("\nContact Book Menu:")
            print("1. Add Vendor")
            print("2. Get Vendor")
            print("3. Remove Vendor")
            print("4. Update Vendor")
            print("5. Exit")
            choice = input("Select an option (1-5): ")

            if choice == '1':
                name = input("Enter vendor name: ")
                phone = input("Enter phone number: ")
                email = input("Enter email address: ")
                self.add(name, phone, email)
            elif choice == '2':
                name = input("Enter vendor name to retrieve: ")
                vendor = self.get(name)
                if vendor:
                    print(f"Details for '{name}': {vendor}")
            elif choice == '3':
                name = input("Enter vendor name to remove: ")
                self.remove(name)
            elif choice == '4':
                name = input("Enter vendor name to update: ")
                phone = input("Enter new phone number (Press ENTER to skip): ")
                email = input("Enter new email address (Press ENTER to skip): ")
                updated_details = {}
                if phone:
                    updated_details["Phone"] = phone
                if email:
                    updated_details["Email"] = email
                self.update(name, **updated_details)
            elif choice == '5':
                print("Exiting Contact Book.")
                break

ContactBook().menu()
            