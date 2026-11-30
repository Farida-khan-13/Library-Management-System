
import json
from datetime import date
from resources import Book, DigitalResource
from loan import Loan
from models import Member


FILE = "data/library_data.json"


def save_data(library):
    data = {
        "members": [
            {"id": m.member_id, "name": m.name}
            for m in library.members
        ],
        "resources": [
            {
                "id": r.resource_id,
                "title": r.title,
                "type": "Book" if isinstance(r, Book) else "Digital"
            }
            for r in library.resources
        ],
        "loans": [
            {
                "member_id": l.member.member_id,
                "resource_id": l.resource.resource_id,
                "returned": l.returned,
                "issue_date": l.issue_date.isoformat(),
                "due_date": l.due_date.isoformat(),
                "fine": l.fine
            }
            for l in library.loans
        ]
    }

    try:
        with open(FILE, "w") as file:
            json.dump(data, file, indent=4)
        print("Data saved successfully!")
    except (OSError, TypeError) as e:
        print("Error saving data:", e)


def load_data(library):
    try:
        with open(FILE, "r") as file:
            data = json.load(file)

        library.members = [
            Member(m["id"], m["name"])
            for m in data["members"]
        ]

        library.resources = []

        for r in data["resources"]:
            if r["type"] == "Book":
                resource = Book(r["id"], r["title"])
            else:
                resource = DigitalResource(r["id"], r["title"])

            library.resources.append(resource)

        library.loans = []

        for l in data["loans"]:
            member = next(
                m for m in library.members
                if m.member_id == l["member_id"]
            )

            resource = next(
                r for r in library.resources
                if r.resource_id == l["resource_id"]
            )

            loan = Loan(member, resource)
            loan.returned = l["returned"]
            loan.issue_date = date.fromisoformat(l["issue_date"])
            loan.due_date = date.fromisoformat(l["due_date"])
            loan.fine = l["fine"]

            library.loans.append(loan)

    except FileNotFoundError:
        print("No previous data found. Starting fresh.")

    except (json.JSONDecodeError, KeyError, ValueError, OSError) as e:
        print("Error loading data:", e)
