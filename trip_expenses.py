"""Учёт расходов в поездке."""


class TripExpense:
    """Один расход в поездке. Хранит только свои данные."""

    def __init__(self, category, amount, city, date):
        self.category = category
        self.amount = amount
        self.city = city
        self.date = date
