import json,requests
from lxml import html
from datetime import datetime


all_link=[]
for i in range(1,11):
    all_link.append(f"https://quotes.toscrape.com/page/{i}/")


all=[]
for url in all_link:
    response = requests.get(url)
    data = response.text
    tree = html.fromstring(data)

    for i in tree.xpath("//div[@class='quote']"):
        d={}
        d["scraped at"] = datetime.now().strftime("%Y-%m-%dT%H:%M:%S")
        quote=i.xpath("string(./span[@class='text']/text())")
        author=i.xpath("string(.//small[@class='author']/text())")
        tag=i.xpath(".//a[@class='tag']/text()")
        d["author"]=author
        d["quote"]=quote
        d["tag"]=tag
        all.append(d)

    print("page",url,"done")

f=open("p2_output.json","w",encoding="utf-8")
json.dump(all,f,indent=4,ensure_ascii=False)
f.close()

