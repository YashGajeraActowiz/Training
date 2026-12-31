from lxml import html
import re,json
from datetime import datetime

with open('p1_data.html','r',encoding='utf-8') as f:
    data=f.read()

tree=html.fromstring(data)
# print(tree)

scraped_at=datetime.now().strftime("%Y-%m-%dT%H:%M:%S")

book_name=tree.xpath("string(//div[@class='col-sm-6 product_main']/h1/text())")

book_price=tree.xpath("string(//div[@class='col-sm-6 product_main']//p[@class='price_color']/text())")

book_img=tree.xpath("string(//div[@class='item active']//img/@src)")
link_img=re.search("media/cache",book_img)
book_img="https://books.toscrape.com/"+book_img[link_img.span()[0]:]

book_dis=tree.xpath("string(//div[@id='product_description']/following-sibling::p)")

# book_info={}
# book_info_key=tree.xpath("//table[@class='table table-striped']//th/text()")
# book_info_value=tree.xpath("//table[@class='table table-striped']//td/text()")
# for i in range(len(book_info_value)):
#     if "£" in book_info_value[i]:
#         book_info[book_info_key[i]] = book_info_value[i].replace("£","")
#     book_info[book_info_key[i]]=book_info_value[i]
book_info=tree.xpath("//table[@class='table table-striped']/tr")
book_info_data={}
for book in book_info:
    book_info_data[book.xpath("string(.//th/text())")]=book.xpath("string(.//td/text())").replace("£","")

output={}
output["scraped_at"]=scraped_at
output["book_name"]=book_name
output["currency_apply"]="£"
output["book_price"]=book_price.replace("£","")
output["book_img"]=book_img
output["book_discription"]=book_dis
output["book_information"]=book_info_data

f=open("p1_output.json","w",encoding="UTF-8")
json.dump(output,f, indent=4,ensure_ascii=False)
f.close()
