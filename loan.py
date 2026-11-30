
from datetime import date, timedelta


class Loan:

    def __init__(self, member, resource):
        self.member = member
        self.resource = resource
        self.issue_date = date.today()
        self.due_date = self.issue_date + timedelta(
            days=resource.loan_period()
        )
        self.returned = False
        self.fine = 0

    def return_resource(self):
        self.returned = True
        print("Resource returned successfully!")

    def calculate_fine(self, overdue_days):
        return self.resource.calculate_fine(overdue_days)

    def get_overdue_days(self):
        if self.returned:
            return 0

        days = (date.today() - self.due_date).days
        return max(0, days)

    def __str__(self):
        return f"{self.resource.title} issued to {self.member.name}"
