import json,re
import requests
from lxml import html
from datetime import datetime
scraped_at=datetime.now().strftime("%Y-%m-%dT%H:%M:%S")

url="https://www.uniqlo.com/jp/ja/products/E486171-000/00?colorDisplayCode=69&sizeDisplayCode=004"

res=requests.get(url)
data=res.content
tree=html.fromstring(data)

json_data_string=tree.xpath("string(//script[contains(text(),'__PRELOADED_STATE__')]/text())")
json_data_string=json_data_string.split("window.__PRELOADED_STATE__ =")[1]
json_data=json.loads(json_data_string)


pdp=json_data.get("pdp",{}).get("product",{})
# entity.pdpEntity['E470067-000-00'].product.name
pdpEntity=json_data.get("entity",{}).get("pdpEntity",{})[pdp]
product_id=pdpEntity.get("product",{}).get("representative",{}).get("communicationCode",{}).split("-")[0]
product_name=pdpEntity.get("product",{}).get("name",{})

# entity.pdpEntity['E486171-000-00'].product.prices.base.value
product_price=float(pdpEntity.get("product",{}).get("prices",{}).get("base",{}).get("value",{}))
# entity.pdpEntity['E486171-000-00'].product.prices.base.currency
currency_system=pdpEntity.get("product",{}).get("prices",{}).get("base",{}).get("currency",{}).get("code",{})

# entity.pdpEntity['E486171-000-00'].product.sizes[0].name
sizes=[i.get("name",{}) for i in pdpEntity.get("product",{}).get("sizes",{})]
# print(sizes)

# entity.pdpEntity['E486171-000-00'].product.rating.average
rating=pdpEntity.get("product",{}).get("rating",{}).get("average",{})
review=pdpEntity.get("product",{}).get("rating",{}).get("count",{})

# entity.pdpEntity['E486171-000-00'].product.colors[0].name
colours=[i.get("name",{}) for i in pdpEntity.get("product",{}).get("colors",{})]

# entity.pdpEntity['E486171-000-00'].product.images.features[0].text
product_dis=[i.get("text",{}) for i in pdpEntity.get("product",{}).get("images",{}).get("features",{})]

# entity.pdpEntity['E486171-000-00'].product.composition
product_materials=pdpEntity.get("product",{}).get("composition",{})

# entity.pdpEntity['E486171-000-00'].product.breadcrumbs.category.locale
# entity.pdpEntity['E486171-000-00'].product.breadcrumbs.subcategory.locale
category=pdpEntity.get("product",{}).get("breadcrumbs",{}).get("category",{}).get("locale",{})
subcategory=pdpEntity.get("product",{}).get("breadcrumbs",{}).get("subcategory",{}).get("locale",{})


# entity.pdpEntity['E486171-000-00'].product.representative.color.displayCode
# entity.pdpEntity['E486171-000-00'].product.representative.color.name
colour_displaycode=pdpEntity.get("product",{}).get("representative",{}).get("color",{}).get("displayCode",{})
colour_name=pdpEntity.get("product",{}).get("representative",{}).get("color",{}).get("name",{})

# entity.pdpEntity['E486171-000-00'].product.representative.size.displayCode
# entity.pdpEntity['E486171-000-00'].product.representative.size.name
size_displaycode=pdpEntity.get("product",{}).get("representative",{}).get("size",{}).get("displayCode",{})
size_name=pdpEntity.get("product",{}).get("representative",{}).get("size",{}).get("name",{})

# entity.pdpEntity['E486171-000-00'].product.prices.promo.value
promotion_price=pdpEntity.get("product").get("prices").get("promo").get("value")

img=[]
# entity.pdpEntity['E486171-000-00'].product.images.main
if pdpEntity.get("product",{}).get("images",{}).get("main",{}).get(str(colour_displaycode),{}):
    img.append(pdpEntity.get("product",{}).get("images",{}).get("main",{}).get(str(colour_displaycode),{}).get("image",{}))
# entity.pdpEntity['E486171-000-00'].product.images.sub[0].image
for i in pdpEntity.get("product",{}).get("images",{}).get("sub",{}):
    img.append(i.get("image",{}))

# entity.pdpEntity['E486171-000-00'].product.representative.communicationCode
variant_id=pdpEntity.get("product",{}).get("representative",{}).get("communicationCode",{})

promotion_available=pdpEntity.get("product",{}).get("prices",{}).get("promo",{})

output={
        "style_id": product_id,
        "variant_id": variant_id,
        "product_name": product_name,
        "description": product_dis,
        "category": category,
        "subcategory": subcategory,
        "colour": colour_name,
        "size": size_name,
        "material": product_materials,
        # "list_price": 4990,
        "selling_price": product_price,
        "currency": currency_system,
        "promotion_available": bool(1) if pdpEntity.get("product",{}).get("prices",{}).get("promo",{}) else bool(0),
        "is_discounted": pdpEntity.get("product",{}).get("productLifeCycleData",{}).get("isDiscontinuedProduct",{}),
        "promo_price": promotion_price,
        # "in_stock": true,
        # "stock_status": "In-Stock",
        "variant_url": url,
        "rating_average": rating,
        "review_count": review,
        "image_urls": img,
        "scraped_at": scraped_at
    }

# print(output)
f1=open("t1_output.json","w",encoding="utf-8")
json.dump(output,f1,indent=4,ensure_ascii=False)
f1.close()

f2=open("currant_json.json","w",encoding="utf-8")
f2.write(json_data_string)
f2.close()