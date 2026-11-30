"""Учёт расходов в поездке."""


class TripExpense:
    """Один расход в поездке. Хранит только свои данные."""

    def __init__(self, category, amount, city, date):
        self.category = category
        self.amount = amount
        self.city = city
        self.date = date


class TripManager:
    """Менеджер поездки: хранит расходы и анализирует их."""

    def __init__(self):
        self._expenses = []

    def add_trip_expense(self, category, amount, city, date):
        """Добавляет новый расход."""
        self._expenses.append(TripExpense(category, amount, city, date))

    def total_by_city(self, city):
        """Возвращает общие расходы в городе."""
        return sum(e.amount for e in self._expenses if e.city == city)

    def total_by_category(self, category):
        """Возвращает общие расходы по категории."""
        return sum(e.amount for e in self._expenses if e.category == category)

    def most_expensive_day(self):
        """Возвращает дату и сумму самого дорогого дня поездки.

        Если расходов нет, возвращает None.
        """
        if not self._expenses:
            return None

        totals = {}
        for expense in self._expenses:
            totals[expense.date] = totals.get(expense.date, 0) + expense.amount

        day = max(totals, key=totals.get)
        return day, totals[day]

    def clear_city_expenses(self, city):
        """Удаляет все расходы по указанному городу."""
        self._expenses = [e for e in self._expenses if e.city != city]


def main():
    """Тестовый сценарий."""
    trip = TripManager()

    trip.add_trip_expense("жильё", 4500, "Казань", "2026-07-01")
    trip.add_trip_expense("еда", 1200, "Казань", "2026-07-01")
    trip.add_trip_expense("транспорт", 600, "Казань", "2026-07-02")
    trip.add_trip_expense("жильё", 3800, "Самара", "2026-07-03")
    trip.add_trip_expense("развлечения", 2500, "Самара", "2026-07-03")

    print("Расходы в Казани:", trip.total_by_city("Казань"))
    print("Расходы на жильё:", trip.total_by_category("жильё"))
    print("Самый дорогой день:", trip.most_expensive_day())

    trip.clear_city_expenses("Самара")
    print("Расходы в Самаре после удаления:", trip.total_by_city("Самара"))
    print("Самый дорогой день:", trip.most_expensive_day())


if __name__ == "__main__":
    main()
