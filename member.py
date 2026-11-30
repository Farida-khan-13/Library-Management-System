
from models import Member


class MemberManager:

    def __init__(self):
        self.members = []

    def add_member(self, member_id, name):
        for member in self.members:
            if member.member_id == member_id:
                print("Member ID already exists!")
                return

        member = Member(member_id, name)
        self.members.append(member)
        print("Member added successfully!")

    def search_member(self, member_id):
        for member in self.members:
            if member.member_id == member_id:
                print(member)
                return

        print("Member not found!")

    def view_members(self):
        if not self.members:
            print("No members available.")
        else:
            for member in self.members:
                print(member)
