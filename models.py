
class Member:
    def __init__(self, member_id, name):
        self.member_id = member_id
        self.name = name

    def __str__(self):
        return f"Member ID: {self.member_id}, Name: {self.name}"


class Resource:
    def __init__(self, resource_id, title):
        self.resource_id = resource_id
        self.title = title

    def __str__(self):
        return f"Resource ID: {self.resource_id}, Title: {self.title}"
