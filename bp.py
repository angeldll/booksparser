from bs4 import BeautifulSoup
import argparse
import requests
import json
import csv

def save_json(data, filename="data.json"):
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)
def save_csv(data, filename="data.csv"):
    with open(filename, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["title", "price"])
        writer.writeheader()
        writer.writerows(data)

parser = argparse.ArgumentParser(description="Парсинг книг")
parser.add_argument("--pages", type=int, default=2)
parser.add_argument("--filename", type=str, default="data")
parser.add_argument("--format", type=str, choices=["json", "csv", "both"], default="json")

args = parser.parse_args()

books_data = []
count_books = 0

for page_num in range(1, args.pages + 1):
    URL = f"http://books.toscrape.com/catalogue/page-{page_num}.html"
    print(f"Загрузил страницу {page_num}!")
    html = requests.get(URL, timeout=10)
    soup = BeautifulSoup(html.text, "html.parser")

    books = soup.find_all("article", class_="product_pod")

    for book in books:
        count_books += 1
        name = book.find("h3").find("a").get("title")
        price = book.find("p", class_="price_color").text.replace("Â£", "")
        fltprice = float(price.replace(",", "."))
        books_dict = {"title": "price"}
        books_dict["title"] = name
        books_dict["price"] = fltprice
        books_data.append(books_dict)
        print(f"{name} -> {fltprice}")


if args.format == "json":
    save_json(books_data, filename=f"{args.filename}.json")
    print(f"Сохранили {count_books} книг! Файл сохранен в формате JSON.")
elif args.format == "csv":
    save_csv(books_data, filename=f"{args.filename}.csv")
    print(f"Сохранили {count_books} книг! Файл сохранен в формате CSV.")
elif args.format == "both":
    save_json(books_data, filename=f"{args.filename}.json")
    save_csv(books_data, filename=f"{args.filename}.csv")
    print(f"Сохранили {count_books} книг! Файлы сохранены в форматах JSON и CSV.")