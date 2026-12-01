# Задание 1: деление с обработкой ошибок
try:
    a = int(input("Введи первое число: "))
    b = int(input("Введи второе число: "))
    result = a / b
    print("Результат:", result)
except ValueError:
    print("Введено не число!")
except ZeroDivisionError:
    print("На ноль делить нельзя!")

print("---")

# Задание 2: несколько except и finally
try:
    x = int(input("Введи число: "))
    print("10 / x =", 10 / x)
except ValueError:
    print("Это не число!")
except ZeroDivisionError:
    print("На ноль делить нельзя!")
finally:
    print("Программа завершена.")

print("---")

# Задание 3: запись и чтение файла
with open("hello.txt", "w", encoding="utf-8") as f:
    f.write("Привет\n")
    f.write("Как дела?\n")
    f.write("Пока\n")

with open("hello.txt", "r", encoding="utf-8") as f:
    lines = f.read().split("\n")
print(lines)
real_lines = [x for x in lines if x != ""]
print("Строк в файле:", len(real_lines))

print("---")

# Задание 4: дозапись в файл
with open("hello.txt", "a", encoding="utf-8") as f:
    f.write("Ещё одна строка\n")

with open("hello.txt", "r", encoding="utf-8") as f:
    content = f.read()
print("Содержимое hello.txt после дозаписи:")
print(content)

print("---")

# Задание 5: класс Streamer с методом to_line и функцией загрузки
class Streamer:
    def __init__(self, nickname, subscribers, donates):
        self.nickname = nickname
        self.subscribers = subscribers
        self.donates = donates

    def to_line(self):
        donates_str = ",".join(str(d) for d in self.donates)
        return f"{self.nickname};{self.subscribers};{donates_str}"

    def total_donates(self):
        return sum(self.donates)

    def average_donate(self):
        if len(self.donates) == 0:
            return 0
        return self.total_donates() / len(self.donates)

def streamer_from_line(line):
    nickname, subscribers, donates_str = line.strip().split(";")
    if donates_str == "":
        donates = []
    else:
        donates = [int(d) for d in donates_str.split(",")]
    return Streamer(nickname, int(subscribers), donates)

print("--- Задание 5: круговой тест ---")
s = Streamer("Test", 100, [10, 20])
line = s.to_line()
print("Строка:", line)
s2 = streamer_from_line(line)
print("Загружено:", s2.nickname, s2.subscribers, s2.donates)

print("---")

# Задание 6: сохранение и загрузка списка объектов
def save_to_file(objects, filename):
    with open(filename, "w", encoding="utf-8") as f:
        for obj in objects:
            f.write(obj.to_line() + "\n")

def load_from_file(filename):
    objects = []
    try:
        with open(filename, "r", encoding="utf-8") as f:
            for line in f:
                objects.append(streamer_from_line(line))
    except FileNotFoundError:
        print("Файл не найден, начинаем с пустого списка.")
    except ValueError:
        print("Ошибка в формате данных.")
    return objects

# Задание 7: полная программа
streamers = [
    Streamer("GolubKin", 1200, [500, 150]),
    Streamer("FrostMiron", 800, [100, 50, 25]),
    Streamer("ShadowStorm", 1500, [1000]),
]

save_to_file(streamers, "data.txt")
print("Сохранено 3 стримера в data.txt")

loaded = load_from_file("data.txt")
print("\nЗагружено из файла:")
for st in loaded:
    print(f"Стример: {st.nickname}")
    print(f"Подписчики: {st.subscribers}")
    print(f"Всего донатов: {st.total_donates()}")
    print(f"Средний донат: {st.average_donate()}")
    print()

# Проверка обработки ошибки "файл не найден"
print("--- Проверка загрузки несуществующего файла ---")
empty = load_from_file("no_such_file.txt")
print("Список после ошибки:", empty)