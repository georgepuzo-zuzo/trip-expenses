"""Учёт расходов в поездке."""

import math
from datetime import datetime


def check_text(value: str, field: str) -> str:
    """Проверяет, что значение является непустой строкой."""
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"Поле «{field}» должно быть непустой строкой")
    return value.strip()


class TripExpense:
    """Один расход в поездке. Хранит только свои данные."""

    def __init__(
        self, category: str, amount: float, city: str, date: str
    ) -> None:
        self.category: str = check_text(category, "категория")
        self.city: str = check_text(city, "город")
        self._amount: float
        self._date: str
        # Присваивание через сеттеры, чтобы сразу проверить значения
        self.amount = amount
        self.date = date

    @property
    def amount(self) -> float:
        """Сумма расхода в рублях."""
        return self._amount

    @amount.setter
    def amount(self, value: float) -> None:
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ValueError("Сумма должна быть числом")
        if not math.isfinite(value) or value <= 0:
            raise ValueError("Сумма должна быть положительным числом")
        self._amount = float(value)

    @property
    def date(self) -> str:
        """Дата расхода в формате ГГГГ-ММ-ДД."""
        return self._date

    @date.setter
    def date(self, value: str) -> None:
        if not isinstance(value, str):
            raise ValueError("Дата должна быть строкой")
        try:
            parsed = datetime.strptime(value, "%Y-%m-%d")
        except ValueError as error:
            raise ValueError(
                "Дата должна существовать и иметь формат ГГГГ-ММ-ДД"
            ) from error
        self._date = parsed.date().isoformat()

    def __str__(self) -> str:
        return (
            f"{self.date} | {self.city} | "
            f"{self.category}: {self.amount:.2f} руб."
        )

    def __repr__(self) -> str:
        return (
            f"TripExpense({self.category!r}, {self.amount!r}, "
            f"{self.city!r}, {self.date!r})"
        )

    def __add__(self, other: "TripExpense | float") -> float:
        """Складывает расход с другим расходом или числом."""
        if isinstance(other, TripExpense):
            return self.amount + other.amount
        if isinstance(other, (int, float)):
            return self.amount + other
        return NotImplemented

    def __radd__(self, other: float) -> float:
        """Сложение «число + расход». Нужно для работы sum()."""
        return self.__add__(other)

    def _key(self) -> tuple[float, str, str, str]:
        """Набор полей для сравнения: сначала сумма, потом остальное."""
        return self.amount, self.date, self.city, self.category

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, TripExpense):
            return NotImplemented
        return self._key() == other._key()

    def __lt__(self, other: "TripExpense") -> bool:
        if not isinstance(other, TripExpense):
            return NotImplemented
        return self._key() < other._key()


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
