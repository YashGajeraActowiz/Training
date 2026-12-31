from lxml import html
import requests

def total_book_name():
    all_book_link=[]
    book_page_link = []
    for i in range(1, 50):
        book_page_link.append(f"https://books.toscrape.com/catalogue/page-{i}.html")
    print("all page link find")

    for i in book_page_link:
        response = requests.get(i)
        data = response.text
        tree = html.fromstring(data)
        name = tree.xpath("//h3/a/@href")
        print("page",i,"open")
        for j in name:
            all_book_link.append("https://books.toscrape.com/catalogue/" + j)
        print("page",i,"book added")
    print(all_book_link)
total_book_name()

