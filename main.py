print("===== CONTACT BOOK =====")

contacts = []

while True:
    print("""
1. Add contact
2. View contacts
3. Search contact
4. Delete contact
5. Exit
""")

    choice = int(input("Enter your choice (1,2,3,4,5): "))

    # Add contact
    if choice == 1:
        name = input("Enter contact name: ")
        phone = input("Enter phone number: ")
        email = input("Enter email: ")

        contact = {
            "Name": name,
            "Phone": phone,
            "Email": email
        }

        contacts.append(contact)

        print("Contact added!")
        print("---------------------------")

    # View contacts
    elif choice == 2:
        if not contacts:
            print("No contacts saved yet!")
        else:
            i = 1

            for contact in contacts:
                print(f"{i}. {contact['Name']}")
                print(f"   Phone: {contact['Phone']}")
                print(f"   Email: {contact['Email']}")
                print("---------------------------")
                i += 1

    # Search contact
    elif choice == 3:
        search = input("Enter name to search: ").lower()

        found = False

        for contact in contacts:
            if contact["Name"].lower() == search:
                print("Contact found!")
                print(f"Name: {contact['Name']}")
                print(f"Phone: {contact['Phone']}")
                print(f"Email: {contact['Email']}")
                print("---------------------------")

                found = True
                break

        if not found:
            print("Contact not found!")
            print("---------------------------")

    # Delete contact
    elif choice == 4:
        if not contacts:
            print("No contacts saved yet!")
        else:
            i = 1

            for contact in contacts:
                print(f"{i}. {contact['Name']}")
                i += 1

            which = int(input("Which contact do you want to delete? "))

            if 1 <= which <= len(contacts):
                contacts.pop(which - 1)
                print("Contact deleted!")
            else:
                print("Invalid contact number!")

            print("---------------------------")

    # Exit
    elif choice == 5:
        print("Goodbye!")
        break

    else:
        print("Invalid choice!")

        

    