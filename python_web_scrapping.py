from bs4 import BeautifulSoup


with open("books.html") as file:
    html_content = file.read()


soup = BeautifulSoup(html_content, "html.parser")


book_cards = soup.find_all("div", class_="card")


for book in book_cards:
    title = book.find("h5", class_="book-title").text
    author = book.find("p", class_="book-author").text
    price_text = book.find("a", class_="btn").text
    
    
    price = price_text.replace("Buy for ", "")
    
    print(f"Book Title: {title}")
    print(f"Author Name: {author}")
    print(f"Price: {price}")
    

