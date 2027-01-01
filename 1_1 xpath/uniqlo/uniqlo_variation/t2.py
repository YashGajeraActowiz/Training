import json,requests

from lxml import html
from datetime import datetime
scraped_at=datetime.now().strftime("%Y-%m-%dT%H:%M:%S")
url="https://www.uniqlo.com/jp/ja/products/E486171-000/00?colorDisplayCode=57&sizeDisplayCode=009"
var_url=requests.get()
tree=html.fromstring(data)

json_data_string=tree.xpath("string(//script[contains(text(),'__PRELOADED_STATE__')]/text())")
json_data_string=json_data_string.split("window.__PRELOADED_STATE__ =")[1]
json_data=json.loads(json_data_string)
pdp=json_data.get("pdp",{}).get("product",{})
# entity.pdpEntity['E470067-000-00'].product.name
pdpEntity=json_data.get("entity",{}).get("pdpEntity",{})[pdp]
product_name=pdpEntity.get("product",{}).get("name",{})

# entity.pdpEntity['E486171-000-00'].product.prices.base.value
product_price=float(pdpEntity.get("product",{}).get("prices",{}).get("base",{}).get("value",{}))
# entity.pdpEntity['E486171-000-00'].product.prices.base.currency
currency_system=pdpEntity.get("product",{}).get("prices",{}).get("base",{}).get("currency",{})

# entity.pdpEntity['E486171-000-00'].product.sizes[0].name
sizes=[i.get("name",{}) for i in pdpEntity.get("product",{}).get("sizes",{})]
# print(sizes)

# entity.pdpEntity['E486171-000-00'].product.rating.average
rating=pdpEntity.get("product",{}).get("rating",{}).get("average",{})

# entity.pdpEntity['E486171-000-00'].product.colors[0].name
colours=[i.get("name",{}) for i in pdpEntity.get("product",{}).get("colors",{})]



output={
    "pdp":pdp,
"product_name":product_name,
'product_price':product_price,
'currency_system':currency_system,
'sizes':sizes,
'rating':rating,
'colours':colours,
    "scraped_at":scraped_at
}


print(output)
f1=open("t1_output.json","w",encoding="utf-8")
json.dump(output,f1,indent=4,ensure_ascii=False)
f1.close()