"""Практическая работа № 4.

Полиморфизм. Перегрузка операторов. Абстрактные классы и интерфейсы
(модуль abc).
"""

from abc import ABC, abstractmethod
import math


def section(number, title):
    """Печатает заголовок задания."""
    print()
    print("=" * 72)
    print(f"ЗАДАНИЕ {number}. {title}")
    print("=" * 72)


# ---------------------------------------------------------------------------
# Блок 1. Полиморфизм: общий интерфейс (задания 1-5)
# ---------------------------------------------------------------------------

class Cat:
    """Кошка: собственная реализация speak()."""

    def speak(self):
        return "Мяу"


class Robot:
    """Робот: класс никак не связан с Cat, но умеет speak()."""

    def speak(self):
        return "Бип-буп"


class Human:
    """Человек: ещё один независимый класс с методом speak()."""

    def speak(self):
        return "Привет, я человек"


def task01():
    """Задание 1. Утиная типизация."""
    section(1, "Утиная типизация")
    participants = [Cat(), Robot(), Human(), "просто строка"]
    for member in participants:
        try:
            # Duck typing проверяет не тип, а наличие метода speak().
            # Отсутствие метода обнаруживается только при вызове.
            print(f"{type(member).__name__}: {member.speak()}")
        except AttributeError as exc:
            print(f"AttributeError: {exc}")


class Bird:
    """Птица: имя и общий способ перемещения."""

    def __init__(self, name):
        self.name = name

    def move(self):
        return "Перемещается"


class Sparrow(Bird):
    """Воробей: переопределяет move()."""

    def move(self):
        return "Летит"


class Penguin(Bird):
    """Пингвин: переопределяет move() по-своему."""

    def move(self):
        return "Плавает"


def task02():
    """Задание 2. Полиморфизм подтипов."""
    section(2, "Полиморфизм подтипов")
    birds = [Bird("Птица"), Sparrow("Воробей"), Penguin("Пингвин")]
    for bird in birds:
        print(f"{bird.name}: {bird.move()}")
    # Полиморфизм подтипов: объекты связаны наследованием, вызов move()
    # разрешается по фактическому классу объекта.
    print(f"isinstance(Sparrow, Bird): {isinstance(birds[1], Bird)}")
    print(f"isinstance(Penguin, Bird): {isinstance(birds[2], Bird)}")


class Car:
    """Машина: не связана с классами задания 1, но имеет speak()."""

    def speak(self):
        return "Вр-р-р двигателя"


def speak_all(participants):
    """Вызывает speak() у каждого элемента без проверки типов."""
    for participant in participants:
        print(participant.speak())


def task03():
    """Задание 3. Полиморфная функция."""
    section(3, "Полиморфная функция")
    participants = [Cat(), Robot(), Human(), Car()]
    speak_all(participants)
    # Функция не менялась при добавлении Car: достаточно, чтобы у объекта
    # был метод speak(). Код расширяется без правок обработчика.


class Book:
    """Книга: человекочитаемое и отладочное представления."""

    def __init__(self, title, author):
        self.title = title
        self.author = author

    def __str__(self):
        return f"{self.title} - {self.author}"

    def __repr__(self):
        return f"Book('{self.title}')"


def task04():
    """Задание 4. Строковые представления: __str__ и __repr__."""
    section(4, "Строковые представления: __str__ и __repr__")
    books = [
        Book("Мастер и Маргарита", "М. Булгаков"),
        Book("Преступление и наказание", "Ф. Достоевский"),
        Book("Солярис", "С. Лем"),
    ]
    for book in books:
        print(book)          # print(book) вызывает __str__
    print(books)             # печать списка вызывает __repr__ элементов
    # __str__ - для пользователя, __repr__ - для отладки; список печатается
    # через __repr__, поэтому без него были бы видны адреса объектов.


class Item:
    """Товар: фиксированная цена."""

    def __init__(self, name, price):
        self.name = name
        self.price = price

    def total(self):
        return self.price


class Service:
    """Услуга: стоимость зависит от ставки и числа часов."""

    def __init__(self, name, hourly_rate, hours):
        self.name = name
        self.hourly_rate = hourly_rate
        self.hours = hours

    def total(self):
        return self.hourly_rate * self.hours


def task05():
    """Задание 5. Полиморфные агрегаты."""
    section(5, "Полиморфные агрегаты")
    positions = [
        Item("Клавиатура", 3500),
        Service("Настройка", 1200, 2),
        Item("Мышь", 900),
        Service("Диагностика", 800, 1.5),
        Item("Монитор", 18000),
    ]
    total_cost = sum(position.total() for position in positions)
    most_expensive = max(positions, key=lambda position: position.total())
    over_1000 = [position.name for position in positions
                 if position.total() > 1000]
    print(f"Суммарная стоимость: {total_cost:.2f} руб.")
    print(f"Самая дорогая позиция: {most_expensive.name} "
          f"({most_expensive.total():.2f} руб.)")
    print(f"Позиции дороже 1000 руб.: {', '.join(over_1000)}")
    # В расчётах нет isinstance: все позиции понимают сообщение total().


# ---------------------------------------------------------------------------
# Блок 2. Перегрузка операторов (задания 6-10)
# ---------------------------------------------------------------------------

class Vector2D:
    """Вектор на плоскости с перегруженными операциями."""

    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        if not isinstance(other, Vector2D):
            return NotImplemented
        return Vector2D(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        if not isinstance(other, Vector2D):
            return NotImplemented
        return Vector2D(self.x - other.x, self.y - other.y)

    def __mul__(self, other):
        if not isinstance(other, (int, float)):
            return NotImplemented
        return Vector2D(self.x * other, self.y * other)

    def __neg__(self):
        return Vector2D(-self.x, -self.y)

    def __eq__(self, other):
        if not isinstance(other, Vector2D):
            return NotImplemented
        return (self.x, self.y) == (other.x, other.y)

    def __abs__(self):
        return (self.x ** 2 + self.y ** 2) ** 0.5

    def __str__(self):
        return f"Vector2D({self.x}, {self.y})"


def task06():
    """Задание 6. Vector2D: базовые операции."""
    section(6, "Vector2D: базовые операции")
    v1 = Vector2D(1, 2)
    v2 = Vector2D(3, -1)
    print(v1 + v2)                  # __add__
    print(v1 - v2)                  # __sub__
    print(v1 == Vector2D(1, 2))     # __eq__
    print(abs(v2))                  # __abs__
    print(v1)                       # __str__
    # Оператор -> метод: + -> __add__, - -> __sub__, == -> __eq__,
    # abs() -> __abs__, print() -> __str__. Исходные векторы не изменились.


def task07():
    """Задание 7. Vector2D: расширение операций."""
    section(7, "Vector2D: расширение операций")
    v = Vector2D(2, -3)
    print(v * 3)                    # __mul__
    print(-v)                       # __neg__
    try:
        print(v * "текст")
    except TypeError as exc:
        print(f"TypeError: {exc}")
    # __mul__ вернул NotImplemented для чужого типа: Python попробовал
    # отражённую операцию и сам поднял TypeError. Оба метода создают новый
    # объект, не изменяя исходный вектор.


class Money:
    """Денежная сумма: операции только в одной валюте."""

    def __init__(self, amount, currency="руб."):
        if amount < 0:
            raise ValueError("Сумма не может быть отрицательной")
        self.amount = round(float(amount), 2)
        self.currency = currency

    def __eq__(self, other):
        return (self.amount, self.currency) == (other.amount, other.currency)

    def __hash__(self):
        return hash((self.amount, self.currency))

    def __lt__(self, other):
        if self.currency != other.currency:
            raise ValueError("Сравнивать можно только одинаковые валюты")
        return self.amount < other.amount

    def __add__(self, other):
        if self.currency != other.currency:
            raise ValueError("Складывать можно только одинаковые валюты")
        return Money(self.amount + other.amount, self.currency)

    def __str__(self):
        return f"{self.amount:.2f} {self.currency}"


def task08():
    """Задание 8. Money: сравнение, хеширование, сложение."""
    section(8, "Money: сравнение, хеширование, сложение")
    wallet = [Money(150), Money(50), Money(300), Money(99.99)]
    for money in sorted(wallet):          # __lt__ без key
        print(money)
    total = wallet[0]
    for money in wallet[1:]:
        total = total + money             # __add__ создаёт новый объект
    print(f"Итого: {total}")
    try:
        Money(100) < Money(50, "USD")
    except ValueError as exc:
        print(f"ValueError: {exc}")
    wallet_map = {Money(100): "стипендия"}
    print(f"Money(100) в словаре: {wallet_map[Money(100)]}")
    # __hash__ согласован с __eq__: равные суммы дают одинаковый хеш и
    # находят один и тот же ключ в словаре.


class Track:
    """Музыкальный трек."""

    def __init__(self, title, artist, duration=None):
        self.title = title
        self.artist = artist
        self.duration = duration if duration is not None else Duration(0, 0)

    def __str__(self):
        return f"{self.title} - {self.artist}"


class Playlist:
    """Плейлист: контейнер с протоколами len(), [], + и for."""

    def __init__(self, name="Плейлист"):
        self.name = name
        self.tracks = []

    def add(self, track):
        self.tracks.append(track)

    def __len__(self):
        return len(self.tracks)

    def __getitem__(self, index):
        return self.tracks[index]

    def __add__(self, other):
        merged = Playlist(f"{self.name} + {other.name}")
        merged.tracks = self.tracks + other.tracks
        return merged

    def total_duration(self):
        total = Duration(0, 0)
        for track in self.tracks:
            total = total + track.duration
        return total

    def sorted_by_duration(self):
        return sorted(self.tracks, key=lambda track: track.duration)

    def __str__(self):
        return f"{self.name} (треков: {len(self)})"


def task09():
    """Задание 9. Playlist: контейнерные протоколы."""
    section(9, "Playlist: контейнерные протоколы")
    first = Playlist("Рок")
    first.add(Track("Bohemian Rhapsody", "Queen"))
    first.add(Track("Smells Like Teen Spirit", "Nirvana"))
    second = Playlist("Джаз")
    second.add(Track("So What", "Miles Davis"))

    print(f"len(first) = {len(first)}")
    print(f"first[0] = {first[0]}")
    print(f"first[-1] = {first[-1]}")
    for track in first:                 # for работает через __getitem__
        print(f"  {track}")
    combined = first + second           # __add__ возвращает новый плейлист
    print(f"Объединение: {combined}")
    # Контейнерные протоколы: __len__ подключает len(), __getitem__ -
    # индексацию и цикл for, __add__ - оператор +.


class Duration:
    """Длительность в минутах и секундах."""

    def __init__(self, minutes, seconds):
        self.total_seconds = minutes * 60 + seconds

    def __add__(self, other):
        total = self.total_seconds + other.total_seconds
        return Duration(total // 60, total % 60)

    def __sub__(self, other):
        total = self.total_seconds - other.total_seconds
        if total < 0:
            raise ValueError("Результат не может быть отрицательным")
        return Duration(total // 60, total % 60)

    def __eq__(self, other):
        return self.total_seconds == other.total_seconds

    def __lt__(self, other):
        return self.total_seconds < other.total_seconds

    def __str__(self):
        return f"{self.total_seconds // 60}:{self.total_seconds % 60:02d}"


def task10():
    """Задание 10. Duration: семантика времени."""
    section(10, "Duration: семантика времени")
    print(f"2:50 + 1:20 = {Duration(2, 50) + Duration(1, 20)}")
    try:
        print(Duration(1, 0) - Duration(2, 0))
    except ValueError as exc:
        print(f"ValueError: {exc}")
    durations = [Duration(3, 45), Duration(1, 20), Duration(10, 5),
                 Duration(1, 5)]
    print("Отсортировано:", ", ".join(str(d) for d in sorted(durations)))
    # Семантика интуитивна: + складывает время с переносом секунды,
    # - вычитает, < сравнивает длительности, sorted() работает без key.


# ---------------------------------------------------------------------------
# Блок 3. Абстрактные классы и модуль abc (задания 11-15)
# ---------------------------------------------------------------------------

def task11():
    """Задание 11. Shape(ABC): базовая иерархия."""
    section(11, "Shape(ABC): базовая иерархия")

    class Shape(ABC):
        """Абстрактная фигура: интерфейс и общая логика."""

        def __init__(self, name):
            self.name = name

        @abstractmethod
        def area(self):
            ...

        def describe(self):
            return f"{self.name}: площадь {self.area():.2f}"

    class Circle(Shape):
        """Круг."""

        def __init__(self, radius):
            super().__init__("Круг")
            self.radius = radius

        def area(self):
            return math.pi * self.radius ** 2

    class Rectangle(Shape):
        """Прямоугольник."""

        def __init__(self, width, height):
            super().__init__("Прямоугольник")
            self.width = width
            self.height = height

        def area(self):
            return self.width * self.height

    try:
        Shape("Фигура")
    except TypeError as exc:
        print(f"TypeError: {exc}")

    shapes = [Circle(2), Rectangle(3, 4)]
    for shape in shapes:
        print(shape.describe())
    # Ошибка возникает при создании экземпляра, а не при вызове метода:
    # ABC проверяет полноту реализации наследника заранее.


def task12():
    """Задание 12. Triangle и незавершённый наследник."""
    section(12, "Triangle и незавершённый наследник")

    class Shape(ABC):
        """Абстрактная фигура с площадью и периметром."""

        def __init__(self, name):
            self.name = name

        @abstractmethod
        def area(self):
            ...

        @abstractmethod
        def perimeter(self):
            ...

        def describe(self):
            return (f"{self.name}: площадь {self.area():.2f}, "
                    f"периметр {self.perimeter():.2f}")

    class Circle(Shape):
        """Круг."""

        def __init__(self, radius):
            super().__init__("Круг")
            self.radius = radius

        def area(self):
            return math.pi * self.radius ** 2

        def perimeter(self):
            return 2 * math.pi * self.radius

    class Rectangle(Shape):
        """Прямоугольник."""

        def __init__(self, width, height):
            super().__init__("Прямоугольник")
            self.width = width
            self.height = height

        def area(self):
            return self.width * self.height

        def perimeter(self):
            return 2 * (self.width + self.height)

    class Triangle(Shape):
        """Треугольник: площадь по формуле Герона."""

        def __init__(self, a, b, c):
            super().__init__("Треугольник")
            self.a, self.b, self.c = a, b, c

        def area(self):
            s = (self.a + self.b + self.c) / 2
            return math.sqrt(s * (s - self.a) * (s - self.b) * (s - self.c))

        def perimeter(self):
            return self.a + self.b + self.c

    class BrokenShape(Shape):
        """Незавершённый наследник: perimeter() не реализован."""

        def area(self):
            return 0.0

    try:
        BrokenShape("Сломанная фигура")
    except TypeError as exc:
        print(f"TypeError: {exc}")

    shapes = [Circle(2), Rectangle(3, 4), Triangle(3, 4, 5),
              Triangle(6, 6, 6)]
    for shape in shapes:
        print(shape.describe())
    # ABC защищает от незавершённых классов: ошибка видна сразу при
    # создании объекта и называет нереализованный метод по имени.


def task13():
    """Задание 13. Абстрактное свойство."""
    section(13, "Абстрактное свойство")

    class Figure(ABC):
        """Фигура с абстрактным свойством area."""

        @property
        @abstractmethod
        def area(self):
            ...

        def describe(self):
            return f"{type(self).__name__}: площадь {self.area:.2f}"

    class Rectangle(Figure):
        """Прямоугольник: area - обычное свойство."""

        def __init__(self, width, height):
            self.width = width
            self.height = height

        @property
        def area(self):
            return self.width * self.height

    class Circle(Figure):
        """Круг: area - обычное свойство."""

        def __init__(self, radius):
            self.radius = radius

        @property
        def area(self):
            return math.pi * self.radius ** 2

    try:
        Figure()
    except TypeError as exc:
        print(f"TypeError: {exc}")

    figures = [Rectangle(3, 4), Circle(2)]
    for figure in figures:
        print(figure.describe())
        print(f"  area без скобок = {figure.area:.2f}")
    # @property стоит сверху, @abstractmethod - снизу; наследник реализует
    # area как свойство, и describe() читает self.area без скобок.


def task14():
    """Задание 14. Payment: интерфейс как контракт."""
    section(14, "Payment: интерфейс как контракт")

    class Payment(ABC):
        """Абстрактный платёжный интерфейс."""

        def __init__(self, account):
            self.account = account
            self.paid_total = 0.0

        @abstractmethod
        def pay(self, amount):
            ...

        @abstractmethod
        def refund(self, amount):
            ...

        def info(self):
            return (f"{type(self).__name__}({self.account}): "
                    f"накоплено {self.paid_total:.2f} руб.")

    class CardPayment(Payment):
        """Оплата картой с проверкой баланса."""

        def __init__(self, account, balance):
            super().__init__(account)
            self.balance = balance

        def pay(self, amount):
            if amount > self.balance:
                raise ValueError("Недостаточно средств на карте")
            self.balance -= amount
            self.paid_total += amount
            return True

        def refund(self, amount):
            self.balance += amount
            self.paid_total -= amount

    class CryptoPayment(Payment):
        """Оплата криптовалютой с конвертацией по курсу."""

        def __init__(self, account, rate=90.0):
            super().__init__(account)
            self.rate = rate
            self.balance_usd = 1000.0

        def pay(self, amount):
            needed_usd = amount / self.rate
            if needed_usd > self.balance_usd:
                raise ValueError("Недостаточно средств на криптокошельке")
            self.balance_usd -= needed_usd
            self.paid_total += amount
            return True

        def refund(self, amount):
            self.balance_usd += amount / self.rate
            self.paid_total -= amount

    def process(payments, amount):
        """Проводит оплату через каждый платёжный объект."""
        for payment in payments:
            payment.pay(amount)

    payments = [CardPayment("Иванов", 5000), CryptoPayment("Петров", 92)]
    process(payments, 1000)
    for payment in payments:
        print(payment.info())
    print(f"isinstance(CardPayment, Payment): "
          f"{isinstance(payments[0], Payment)}")
    try:
        Payment("Никто")
    except TypeError as exc:
        print(f"TypeError: {exc}")
    # Интерфейс - контракт операций: process() не знает конкретных классов,
    # ему достаточно, что каждый платёж умеет pay() и refund().


def task15():
    """Задание 15. Контракт без abc: NotImplementedError."""
    section(15, "Контракт без abc: NotImplementedError")

    class Storage:
        """Базовое хранилище с методом-заглушкой."""

        def save(self, data):
            raise NotImplementedError("Реализуйте save в наследнике")

    class MemoryStorage(Storage):
        """Хранилище в памяти."""

        def __init__(self):
            self.data = []

        def save(self, data):
            self.data.append(data)
            print(f"MemoryStorage: сохранено {data!r}")

    class FileStorage(Storage):
        """Файловое хранилище (учебная имитация)."""

        def __init__(self, filename):
            self.filename = filename

        def save(self, data):
            print(f"FileStorage: {data!r} записано в {self.filename}")

    try:
        Storage().save("данные")
    except NotImplementedError as exc:
        print(f"NotImplementedError: {exc}")

    memory = MemoryStorage()
    memory.save("первая запись")
    FileStorage("data.txt").save("отчёт")
    # Здесь ошибка возникает только при вызове метода. ABC из задания 11
    # обнаруживает неполноту раньше - при создании экземпляра, поэтому для
    # проектирования иерархий предпочтительнее abc.


# ---------------------------------------------------------------------------
# Блок 4. Полиморфная обработка и интеграция (задания 16-18)
# ---------------------------------------------------------------------------

def task16():
    """Задание 16. Ведомость фигур."""
    section(16, "Ведомость фигур")

    class Shape(ABC):
        """Абстрактная фигура: площадь и периметр."""

        def __init__(self, name):
            self.name = name

        @abstractmethod
        def area(self):
            ...

        @abstractmethod
        def perimeter(self):
            ...

        def describe(self):
            return (f"{self.name}: площадь {self.area():.2f}, "
                    f"периметр {self.perimeter():.2f}")

    class Circle(Shape):
        """Круг."""

        def __init__(self, radius):
            super().__init__("Круг")
            self.radius = radius

        def area(self):
            return math.pi * self.radius ** 2

        def perimeter(self):
            return 2 * math.pi * self.radius

    class Rectangle(Shape):
        """Прямоугольник."""

        def __init__(self, width, height):
            super().__init__("Прямоугольник")
            self.width = width
            self.height = height

        def area(self):
            return self.width * self.height

        def perimeter(self):
            return 2 * (self.width + self.height)

    class Triangle(Shape):
        """Треугольник."""

        def __init__(self, a, b, c):
            super().__init__("Треугольник")
            self.a, self.b, self.c = a, b, c

        def area(self):
            s = (self.a + self.b + self.c) / 2
            return math.sqrt(s * (s - self.a) * (s - self.b) * (s - self.c))

        def perimeter(self):
            return self.a + self.b + self.c

    shapes = [Circle(2), Rectangle(3, 4), Triangle(3, 4, 5),
              Circle(1.5), Rectangle(5, 2), Triangle(6, 6, 6)]
    for shape in shapes:
        print(shape.describe())

    print("\nПо возрастанию площади:")
    for shape in sorted(shapes, key=lambda s: s.area()):
        print(f"  {shape.name}: {shape.area():.2f}")

    total_area = sum(shape.area() for shape in shapes)
    largest = max(shapes, key=lambda s: s.area())
    print(f"\nСуммарная площадь: {total_area:.2f}")
    print(f"Самая большая фигура: {largest.name} ({largest.area():.2f})")
    # Ни одного isinstance: контрактом служит абстрактный класс Shape.


def task17():
    """Задание 17. Кошелёк с суммами."""
    section(17, "Кошелёк с суммами")
    wallet = [
        Money(150, "руб."),
        Money(75.50, "руб."),
        Money(10, "USD"),
        Money(250, "руб."),
        Money(99.99, "USD"),
        Money(50, "руб."),
    ]
    rubles = [money for money in wallet if money.currency == "руб."]
    dollars = [money for money in wallet if money.currency == "USD"]

    total = rubles[0]
    for money in rubles[1:]:
        total = total + money
    print(f"Итог по рублям: {total}")

    print("Рубли по возрастанию:",
          ", ".join(str(m) for m in sorted(rubles)))
    print("Доллары по возрастанию:",
          ", ".join(str(m) for m in sorted(dollars)))

    position = wallet.index(Money(250, "руб."))
    print(f"index(Money(250, 'руб.')) = {position}")
    # index() сравнивает элементы через перегруженное __eq__, поэтому
    # находит равную сумму, хотя это другой объект.


def task18():
    """Задание 18. Плейлист-проект."""
    section(18, "Плейлист-проект")
    first = Playlist("Дорога")
    first.add(Track("Highway to Hell", "AC/DC", Duration(3, 28)))
    first.add(Track("The Trooper", "Iron Maiden", Duration(4, 12)))
    first.add(Track("Nothing Else Matters", "Metallica", Duration(6, 28)))
    first.add(Track("Du Hast", "Rammstein", Duration(3, 54)))

    second = Playlist("Вечер")
    second.add(Track("So What", "Miles Davis", Duration(9, 22)))
    second.add(Track("Take Five", "Dave Brubeck", Duration(5, 24)))

    combined = first + second
    print(f"Объединённый плейлист: {combined}")
    print(f"Общая длительность: {combined.total_duration()}")
    print("Треки по возрастанию длительности:")
    for track in combined.sorted_by_duration():
        print(f"  {track.duration}  {track}")
    # __add__ объединяет плейлисты в новый объект, __len__ и __getitem__
    # обеспечивают len() и цикл for, а Duration.__lt__ - сортировку.



def main():
    """Запускает все задания по порядку."""
    for task in (task01, task02, task03, task04, task05,
                 task06, task07, task08, task09, task10,
                 task11, task12, task13, task14, task15,
                 task16, task17, task18):
        task()


if __name__ == "__main__":
    main()
