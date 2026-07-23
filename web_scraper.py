import requests
from bs4 import BeautifulSoup
import csv
from datetime import datetime


# Website from where we want to collect information
url = "https://books.toscrape.com/"

# Send a request to open the website
response = requests.get(url)

# Read the HTML content of the webpage
soup = BeautifulSoup(response.text, "html.parser")

# Find all the book containers on the page
books = soup.find_all("article", class_="product_pod")

print("Website opened successfully!")
print("Books found:", len(books))


# Save the current date and time
scrape_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")


# Keep track of the books that match our price filter
saved_books = 0
total_price = 0


# Open a CSV file to save the book information
with open("books_data.csv", "w", newline="", encoding="utf-8") as file:

    writer = csv.writer(file)

    # Add column names to the CSV file
    writer.writerow(["Book Name", "Price", "Rating", "Date Checked"])

    # Go through each book one by one
    for book in books:

        # Find the book title
        title = book.h3.a["title"]

        # Find the book price
        price = book.find("p", class_="price_color").text

        # Find the rating of the book
        rating = book.find("p", class_="star-rating")["class"][1]

        # Remove the currency symbols and convert the price into a number
        price_value = float(price.replace("Â£", "").replace("£", ""))

        # Only save books that cost less than £30
        if price_value < 30:

            # Save the book information in the CSV file
            writer.writerow([title, price, rating, scrape_time])

            # Count the saved books and add their prices
            saved_books += 1
            total_price += price_value


# Calculate the average price
if saved_books > 0:

    average_price = total_price / saved_books

    print("Books saved:", saved_books)
    print(f"Average price: £{average_price:.2f}")

else:

    print("No books were found under £30.")


print("Book data saved successfully!")