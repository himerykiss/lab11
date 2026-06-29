import csv
import os

file = "prod.csv"
total = 0

print("Нужно купить: ")

with open(file, mode = "r", encoding = "utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        product = row["Продукт"]
        count = int(row["Количество"])
        price = int(row["Цена"])

        item = count * price
        total += item
        print(f"{product} - {count} шт за {price}руб.")
    print(f"Итог: {total}")