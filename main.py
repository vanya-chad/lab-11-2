import pandas as pd

print("--- Задание 1: DataFrame «База игроков» ---")
players = {
    "name":   ["Arthas", "Jaina", "Thrall", "Sylvanas", "Illidan", "Anduin"],
    "level":  [60, 45, 52, 78, 71, 33],
    "klass":  ["Воин", "Маг", "Шаман", "Лучник", "Демонолог", "Паладин"],
    "donate": [500, 1200, 300, 2400, 1800, 150]
}
df = pd.DataFrame(players)
print(df.head(2))

print("\n--- Задание 2: CSV (запись и чтение) ---")
df.to_csv("dataset.csv", index=False, encoding="utf-8")
df2 = pd.read_csv("dataset.csv", encoding="utf-8")
df2.info()

print("\n--- Задание 3: Фильтрация (level > 50 и klass == 'Маг') ---")
result = df[(df["level"] > 50) & (df["klass"] == "Маг")]
print(result)

print("\n--- Задание 4: Сортировка по донатам ---")
top = df.sort_values("donate", ascending=False)
print(top.head(3))

print("\n--- Задание 5: Новая колонка tax ---")
df["tax"] = df["donate"] * 0.13
print(df[["name", "donate", "tax"]].head(3))

print("\n--- Задание 6: Группировка по классу ---")
avg = df.groupby("klass")["donate"].mean()
print(avg)

print("\n--- Задание 7: Сохранение rich_players.csv ---")
rich = df[df["level"] > 50]
rich.to_csv("rich_players.csv", index=False, encoding="utf-8")
print("Сохранено:", len(rich), "строк")