from collections import Counter
from operator import attrgetter

from solution import Product, group_by_category, group_by_category_agg, test_method
from expression_patterns import (
    show_verified,
    unique_categories,
    dictionary_comprehension,
    gen_expression,
    product_filter,
    product_filter_status,
)

productList: Product = [
    Product(name="cement", category="concrete", gwp=0.9),
    Product(name="rebar", category="steel", gwp=2.1),
    Product(name="slab", category="concrete", gwp=0.3),
    Product(name="beam", category="steel", gwp=1.3),
    Product(name="tile", category="masonry", gwp=0.5),
    Product(name="brick", category="masonry", gwp=0.3),
]

verifiers = [
    "EPD Norge",
    "IBU",
    "INIES",
    "EPD Norge",
    "IBU",
    "EPD Norge",
    "EPD International",
    "IBU",
    "INIES",
    "EPD Norge",
    "IBU",
    "EPD Italy",
    "IBU",
    "INIES",
    "EPD Norge",
]


###########################################
# count of each iten in array


res = Counter(verifiers)
res2 = res.most_common(3)
# print(f"group by ${res2}")

###########################################
# sort by some key

s_result = sorted(productList, key=attrgetter("gwp", "name"), reverse=False)
# print(s_result)

###########################################
# group by
grp_result: dict[str, list[Product]] = group_by_category(productList)
# print(grp_result)

###########################################
# enumerate
categories = ["concrete", "steel", "masonry", "wood", "glass"]

catDict: dict[str, int] = {}
for ind, c in enumerate(categories):
    catDict[c] = ind + 1

# print(catDict)

###########################################
# unique

records = [
    {"product": "cement", "provider": "Ökobaudat"},
    {"product": "cement", "provider": "INIES"},
    {"product": "rebar", "provider": "Ökobaudat"},
    {"product": "tile", "provider": "EPD Norge"},
    {"product": "brick", "provider": "INIES"},
    {"product": "tile", "provider": "INIES"},
]

count_of_each_item = Counter(rec["product"] for rec in records)
# print(count_of_each_item)


unq = {prod for prod, count in count_of_each_item.items() if count == 1}
print(unq)

###############################################################
names = ["cement", "rebar", "tile", "brick"]
gwps = [0.9, 2.1, 0.5, 0.3]

combine = list(zip(names, gwps, strict=True))

final_product = [{"name": name, "gwp": gwp} for name, gwp in combine]

print(final_product)
###############################################################

products = [
    Product(name="cement", category="concrete", gwp=0.9),
    Product(name="rebar", category="steel", gwp=2.1),
    Product(name="slab", category="concrete", gwp=0.7),
    Product(name="beam", category="steel", gwp=1.8),
    Product(name="brick", category="masonry", gwp=0.3),
    Product(name="tile", category="masonry", gwp=0.5),
]

grp_agg_result = group_by_category_agg(products)
print(grp_agg_result)

###############################################################

show_verified()
unique_categories()
dictionary_comprehension()
gen_expression()
product_filter()
product_filter_status()
test_method()
