
from library import Library
from storage import save_data, load_data


library = Library()
load_data(library)


while True:
    print("\n========== LIBRARY MANAGEMENT SYSTEM ==========")
    print("1. Add Member")
    print("2. Add Book")
    print("3. Add Digital Resource")
    print("4. View Members")
    print("5. View Resources")
    print("6. Issue Resource")
    print("7. Return Resource")
    print("8. Reconciliation Report")
    print("9. Search Member")
    print("10. Search Resource")
    print("11. Save and Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        member_id = input("Enter Member ID: ")
        name = input("Enter Member Name: ")
        library.add_member(member_id, name)

    elif choice == "2":
        resource_id = input("Enter Book ID: ")
        title = input("Enter Book Title: ")
        library.add_book(resource_id, title)

    elif choice == "3":
        resource_id = input("Enter Resource ID: ")
        title = input("Enter Resource Title: ")
        library.add_digital_resource(resource_id, title)

    elif choice == "4":
        library.view_members()

    elif choice == "5":
        library.view_resources()

    elif choice == "6":
        member_id = input("Enter Member ID: ")
        resource_id = input("Enter Resource ID: ")
        library.issue_resource(member_id, resource_id)

    elif choice == "7":
        resource_id = input("Enter Resource ID: ")

        try:
            overdue_days = int(input("Enter overdue days: "))
            library.return_resource(resource_id, overdue_days)
        except ValueError:
            print("Please enter a valid number!")

    elif choice == "8":
        library.reconciliation_report()

    elif choice == "9":
        member_id = input("Enter Member ID: ")
        library.search_member(member_id)

    elif choice == "10":
        resource_id = input("Enter Resource ID: ")
        library.search_resource(resource_id)

    elif choice == "11":
        save_data(library)
        print("Thank you for using Library Management System!")
        break

    else:
        print("Invalid choice! Please try again.")
