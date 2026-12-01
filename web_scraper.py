
import requests
from bs4 import BeautifulSoup
import pandas as pd
from urllib.parse import urljoin

base_url = "https://books.toscrape.com/"
current_url = base_url

all_books = []

while current_url:

    response = requests.get(current_url, timeout=20)

    if response.status_code != 200:
        print("Website request failed!")
        break

    soup = BeautifulSoup(response.text, "html.parser")

    books = soup.find_all("article", class_="product_pod")

    for book in books:

        title = book.h3.a["title"]

        price = book.find(
            "p", class_="price_color"
        ).text.strip()

        availability = book.find(
            "p", class_="instock availability"
        ).text.strip()

        rating = book.p["class"][1]

        book_url = urljoin(
            current_url, book.h3.a["href"]
        )

        all_books.append({
            "Title": title,
            "Price": price,
            "Availability": availability,
            "Rating": rating,
            "Book_URL": book_url
        })

    next_button = soup.find("li", class_="next")

    if next_button:
        next_link = next_button.a["href"]
        current_url = urljoin(current_url, next_link)
    else:
        current_url = None

    print("Books collected:", len(all_books))

# Convert to DataFrame
df = pd.DataFrame(all_books)

# Save CSV
df.to_csv("books_dataset.csv", index=False)

print("\nScraping completed!")
print("Total books:", len(df))
print(df.head())
