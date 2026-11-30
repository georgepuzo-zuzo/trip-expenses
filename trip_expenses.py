"""Учёт расходов в поездке."""

import math
from collections.abc import Iterator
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
    """Менеджер поездки: коллекция расходов и их анализ."""

    def __init__(self) -> None:
        self._expenses: list[TripExpense] = []

    def add_trip_expense(
        self, category: str, amount: float, city: str, date: str
    ) -> TripExpense:
        """Добавляет новый расход и возвращает его."""
        expense = TripExpense(category, amount, city, date)
        self._expenses.append(expense)
        return expense

    def total_by_city(self, city: str) -> float:
        """Возвращает общие расходы в городе."""
        return sum((e.amount for e in self if e.city == city), 0.0)

    def total_by_category(self, category: str) -> float:
        """Возвращает общие расходы по категории."""
        return sum((e.amount for e in self if e.category == category), 0.0)

    @property
    def total(self) -> float:
        """Все расходы за поездку."""
        return sum((e.amount for e in self), 0.0)

    @property
    def most_expensive_day(self) -> tuple[str, float] | None:
        """Дата и сумма самого дорогого дня поездки.

        Если расходов нет, возвращает None.
        """
        if not self._expenses:
            return None

        totals: dict[str, float] = {}
        for expense in self:
            totals[expense.date] = totals.get(expense.date, 0) + expense.amount

        day = max(totals, key=totals.__getitem__)
        return day, totals[day]

    def clear_city_expenses(self, city: str) -> int:
        """Удаляет расходы по городу и возвращает их количество."""
        count_before = len(self)
        self._expenses = [e for e in self if e.city != city]
        return count_before - len(self)

    def __len__(self) -> int:
        return len(self._expenses)

    def __getitem__(self, key: int | str) -> TripExpense | list[TripExpense]:
        """Номер даёт один расход, название города даёт список расходов."""
        if isinstance(key, int):
            return self._expenses[key]
        if isinstance(key, str):
            found = [e for e in self if e.city == key]
            if not found:
                raise KeyError(f"Нет расходов в городе {key}")
            return found
        raise TypeError("Ключ должен быть номером или названием города")

    def __iter__(self) -> Iterator[TripExpense]:
        return iter(self._expenses)


def main() -> None:
    """Тестовый сценарий."""
    print("=== Создание менеджера и добавление расходов ===")
    trip = TripManager()
    trip.add_trip_expense("жильё", 4500, "Казань", "2026-07-01")
    trip.add_trip_expense("еда", 1200, "Казань", "2026-07-01")
    trip.add_trip_expense("транспорт", 600, "Казань", "2026-07-02")
    trip.add_trip_expense("жильё", 3800, "Самара", "2026-07-03")
    trip.add_trip_expense("развлечения", 2500, "Самара", "2026-07-03")
    print("Расходов в списке, len(trip):", len(trip))

    print("\n=== Обход коллекции циклом for ===")
    for number, expense in enumerate(trip):
        print(f"{number}. {expense}")

    print("\n=== Обращение по индексу и по названию города ===")
    print("trip[0]:", trip[0])
    print("trip[-1]:", trip[-1])
    print('trip["Самара"]:')
    for expense in trip["Самара"]:
        print("  ", expense)
    try:
        print(trip["Омск"])
    except KeyError as error:
        print("Ошибка:", error)

    print("\n=== Анализ расходов ===")
    print(f"Всего за поездку: {trip.total:.2f} руб.")
    print(f"Расходы в Казани: {trip.total_by_city('Казань'):.2f} руб.")
    print(f"Расходы на жильё: {trip.total_by_category('жильё'):.2f} руб.")
    day, day_total = trip.most_expensive_day
    print(f"Самый дорогой день: {day}, {day_total:.2f} руб.")

    print("\n=== Перегруженные операторы ===")
    first, second = trip[0], trip[1]
    print(f"first + second = {first + second:.2f}")
    print(f"first + 500 = {first + 500:.2f}")
    print(f"sum(trip) = {sum(trip):.2f}")
    print("first == second:", first == second)
    print("first < second:", first < second)
    print("Расходы по возрастанию суммы, sorted(trip):")
    for expense in sorted(trip):
        print("  ", expense)
    print("Самый крупный расход, max(trip):", max(trip))

    print("\n=== Проверка сеттеров ===")
    first.amount = 5000
    print("После first.amount = 5000:", first)
    for wrong_amount in (-100, 0, "много"):
        try:
            first.amount = wrong_amount
        except ValueError as error:
            print(f"amount = {wrong_amount!r}: {error}")
    try:
        first.date = "31.07.2026"
    except ValueError as error:
        print(f"date = '31.07.2026': {error}")
    print("Расход не изменился:", repr(first))

    print("\n=== Удаление расходов по городу ===")
    removed = trip.clear_city_expenses("Самара")
    print(f"Удалено расходов: {removed}, осталось: {len(trip)}")
    day, day_total = trip.most_expensive_day
    print(f"Самый дорогой день: {day}, {day_total:.2f} руб.")


if __name__ == "__main__":
    main()
