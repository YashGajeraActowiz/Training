import json
import re

from lxml import html
from datetime import datetime

with open("product.html","r",encoding="utf-8") as f:
    data=f.read()

tree=html.fromstring(data)

url=tree.xpath("string(//meta[@property='og:url']/@content)")
# sku = re.search(r"/now-product/([^/?#]+)", url).group(1)
sku=url.split("now-product/")[1].replace("/","")
currency=tree.xpath("string(//span[@class='_currency_1u3uk_25 _currencyOverride_6r7vn_6 _isCurrencySymbol_1u3uk_34']/text())")

str_json=tree.xpath("string(//div[@class='_contentWrapper_12ebr_25']/script/text())")
item_json=json.loads(str_json)
brand=item_json.get("brand",{}).get("name",{})
if not brand:
    brand=brandCode_re = (re.search(r'brandCode:\s*"([^"]+)"', data))
    if brand:
        brand=brand.group(1)
mrp=tree.xpath("string(//span[@class='_oldPrice_1u3uk_101 _oldPriceOverride_6r7vn_12']/text())")
title=item_json.get("additionalProperty",{})[0].get("value",{})
size=item_json.get("size",{})
selling_price=item_json.get("offers",{}).get("price",{})
discount_percent=tree.xpath("string(//span[@class='_discountValue_6r7vn_27']/text())")
images=tree.xpath("//div[@class='_media_ku62c_39']//@src")
select_option=[]
nutrition_facts={}
overview=[]
table=tree.xpath("//tbody//tr")
for i in table:
    col_3=i.xpath(".//span[@class='_cellText_1kjew_95']/text()")
    key=col_3[0].split(" /")[0].replace("\n","").strip().replace(" ","")
    nutrition_facts[key]={}
    nutrition_facts[key]["Per serving"] = col_3[1].replace("\n","").strip().replace(" ","") if len(col_3) > 1 else None
    nutrition_facts[key]["daily_value"] = col_3[2].replace("\n","").strip().replace(" ","") if len(col_3) > 2 else None
    overview+=[key,nutrition_facts[key]["Per serving"],nutrition_facts[key]["daily_value"]]
specifications={}
specifications_loop=tree.xpath("//dl[@class='_list_197ql_1']/div")
for i in specifications_loop:
    key=i.xpath("string(./dt[@class='_title_197ql_24']/text())").strip()
    value=i.xpath("string(./dd[@class='_value_197ql_30']/text())").strip()
    specifications[key]=value

serving_note=" ".join(tree.xpath("string(//span[@class='_servingInfo_1kjew_33']/text())").split())

output={
    "url":url,
    "sku":sku,
    "currency":currency,
    "brand":brand,
    "mrp":float(mrp),
    "title":title,
    "size":size,
    "selling_price":selling_price,
    "discount_percent":discount_percent+"%"
    if discount_percent else None,
    "images":images,
    "select_option":select_option,
    "nutrition_facts":nutrition_facts,
    "overview":overview,
    "specifications":specifications,
    "serving_note":serving_note
}

f=open("p3_output.json","w",encoding="UTF-8")
json.dump(output,f, indent=4,ensure_ascii=False)
f.close()