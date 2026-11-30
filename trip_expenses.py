from collections.abc import Iterator


class TripExpense:
    def __init__(
        self, category: str, amount: float, city: str, date: str
    ) -> None:
        self.category: str = category
        self.city: str = city
        self.date: str = date
        self._amount: float = 0
        self.amount = amount

    @property
    def amount(self) -> float:
        return self._amount

    @amount.setter
    def amount(self, value: float) -> None:
        if not isinstance(value, (int, float)) or value <= 0:
            raise ValueError("Сумма должна быть положительным числом")
        self._amount = value

    def __str__(self) -> str:
        return f"{self.date}, {self.city}, {self.category}: {self.amount}"

    def __add__(self, other: "TripExpense") -> float:
        return self.amount + other.amount


class TripManager:
    def __init__(self) -> None:
        self._expenses: list[TripExpense] = []

    def add_trip_expense(
        self, category: str, amount: float, city: str, date: str
    ) -> None:
        expense = TripExpense(category, amount, city, date)
        self._expenses.append(expense)

    def total_by_city(self, city: str) -> float:
        return sum(e.amount for e in self if e.city == city)

    @property
    def most_expensive_day(self) -> tuple[str, float]:
        if not self._expenses:
            return "", 0
        days: dict[str, float] = {}
        for e in self:
            days[e.date] = days.get(e.date, 0) + e.amount
        best_day = max(days, key=days.get)
        return best_day, days[best_day]

    def clear_city_expenses(self, city: str) -> None:
        self._expenses = [e for e in self if e.city != city]

    def __len__(self) -> int:
        return len(self._expenses)

    def __getitem__(self, index: int) -> TripExpense:
        return self._expenses[index]

    def __iter__(self) -> Iterator[TripExpense]:
        return iter(self._expenses)


trip = TripManager()
trip.add_trip_expense("жильё", 4000, "Казань", "2026-07-01")
trip.add_trip_expense("еда", 1500, "Казань", "2026-07-02")
trip.add_trip_expense("билеты", 3000, "Самара", "2026-07-02")

print("Количество расходов:", len(trip))
for expense in trip:
    print(expense)
print("Первый расход:", trip[0])
print("Первый + третий:", trip[0] + trip[2])
print("Расходы в Казани:", trip.total_by_city("Казань"))
print("Самый дорогой день:", trip.most_expensive_day)

try:
    trip[0].amount = -100
except ValueError as error:
    print("Ошибка:", error)

trip.clear_city_expenses("Самара")
print("Расходов после удаления Самары:", len(trip))
