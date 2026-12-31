import json

from lxml import html
from datetime import datetime

with open("p2_data.html","r",encoding="utf-8") as f:
    data=f.read()

tree=html.fromstring(data)

output={}
output["scraped at"]=datetime.now().strftime("%Y-%m-%dT%H:%M:%S")

all=[]

for i in tree.xpath("//div[@class='quote']"):
    d={}
    quote=i.xpath("string(./span[@class='text']/text())")
    author=i.xpath("string(.//small[@class='author']/text())")
    tag=i.xpath(".//a[@class='tag']/text()")
    d["author"]=author
    d["quote"]=quote
    d["tag"]=tag
    all.append(d)

output["Quote"]=all
print(output)

f=open("p2_output.json","w",encoding="utf-8")
json.dump(output,f,indent=4,ensure_ascii=False)
f.close()