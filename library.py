
from models import Member
from resources import Book, DigitalResource
from loan import Loan


class Library:

    def __init__(self):
        self.members = []
        self.resources = []
        self.loans = []

    def add_member(self, member_id, name):
        if not member_id or not name:
            print("Member ID and name cannot be empty!")
            return

        if any(m.member_id == member_id for m in self.members):
            print("Member ID already exists!")
            return

        member = Member(member_id, name)
        self.members.append(member)
        print("Member added successfully!")

    def add_book(self, resource_id, title):
        if not resource_id or not title:
            print("Book ID and title cannot be empty!")
            return

        if any(r.resource_id == resource_id for r in self.resources):
            print("Resource ID already exists!")
            return

        book = Book(resource_id, title)
        self.resources.append(book)
        print("Book added successfully!")

    def add_digital_resource(self, resource_id, title):
        if not resource_id or not title:
            print("Resource ID and title cannot be empty!")
            return

        if any(r.resource_id == resource_id for r in self.resources):
            print("Resource ID already exists!")
            return

        resource = DigitalResource(resource_id, title)
        self.resources.append(resource)
        print("Digital resource added successfully!")

    def search_member(self, member_id):
        for member in self.members:
            if member.member_id == member_id:
                print(member)
                return

        print("Member not found!")

    def search_resource(self, resource_id):
        for resource in self.resources:
            if resource.resource_id == resource_id:
                print(resource)
                return

        print("Resource not found!")

    def issue_resource(self, member_id, resource_id):
        member = next(
            (m for m in self.members if m.member_id == member_id), None
        )
        resource = next(
            (r for r in self.resources if r.resource_id == resource_id), None
        )

        if member is None or resource is None:
            print("Member or resource not found!")
            return

        if any(l.resource == resource and not l.returned for l in self.loans):
            print("Resource is already issued!")
            return

        loan = Loan(member, resource)
        self.loans.append(loan)
        print("Resource issued successfully!")

    def return_resource(self, resource_id, overdue_days):
        if overdue_days < 0:
            print("Overdue days cannot be negative!")
            return

        for loan in self.loans:
            if loan.resource.resource_id == resource_id and not loan.returned:
                fine = loan.calculate_fine(overdue_days)
                loan.return_resource()
                print("Fine: Rs.", fine)
                return

        print("Active loan not found!")

    def view_resources(self):
        if not self.resources:
            print("No resources available.")
        else:
            for resource in self.resources:
                print(resource)

    def view_members(self):
        if not self.members:
            print("No members available.")
        else:
            for member in self.members:
                print(member)

    
    def reconciliation_report(self):
        print("\n--- Reconciliation Report ---")

        issued = 0
        returned = 0
        total_fines = 0

        for loan in self.loans:
            if loan.returned:
                returned += 1
                status = "Returned"
            else:
                issued += 1
                overdue_days = loan.get_overdue_days()

                if overdue_days > 0:
                    status = "Overdue"
                    loan.fine = loan.calculate_fine(overdue_days)
                    total_fines += loan.fine
                else:
                    status = "Issued"

            print(loan, "| Status:", status)

        print("\nTotal Issued:", issued)
        print("Total Returned:", returned)
        print("Total Outstanding Fines: Rs.", total_fines)

