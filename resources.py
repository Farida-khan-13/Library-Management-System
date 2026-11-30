
from models import Resource


class Book(Resource):

    def loan_period(self):
        return 14

    def calculate_fine(self, days):
        return days * 2


class DigitalResource(Resource):

    def loan_period(self):
        return 7

    def calculate_fine(self, days):
        return days * 1
