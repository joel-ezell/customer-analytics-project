customers = ["Han Solo", "Chewbacca", "Leia Organa", "Luke Skywalker", "Obi-Wan Kenobi"]
orders = [
    ("Obi-Wan Kenobi", "Delta-7", 3000, "Ship"),
    ("Obi-Wan Kenobi", "Lightsaber", 950, "Weapon"),
    ("Han Solo", "Blaster", 200, "Weapon"),
    ("Han Solo", "Falcon", 10000, "Ship"),
    ("Chewbacca", "Crossbow Blaster", 300, "Weapon"),
    ("Luke Skywalker", "Power Converter", 20, "Parts"),
    ("Luke Skywalker", "X-Wing", 4000, "Ship"),
    ("Han Solo", "Accelerateration Couch", 400, "Parts"),
    ("Leia Organa", "Y-Wing", 5000, "Ship"),
    ("Chewbacca", "Hyperdrive", 1000, "Parts"),
    ("Luke Skywalker", "Snowspeeder", 3000, "Ship"),
    ("Luke Skywalker", "Lightsaber", 1000, "Weapon")
]
CUSTOMER_ORDER_POSITION = 0
PRODUCT_ORDER_POSITION = 1
PRICE_ORDER_POSITION = 2
CATEGORY_ORDER_POSITION = 3


customer_orders = {
    "Han Solo" : ["Blaster", "Falcon", "Hyperdrive"],
    "Leia Organa" : ["Ship"],
    "Luke Skywalker" : ["Lightsaber", "X-Wing", "Snowspeeder", "Power Converter"]
}

product_categories = {
    "Blaster" : "Weapon",
    "Lightsaber" : "Weapon",
    "Falcon" : "Ship",
    "X-Wing" : "Ship",
    "Y-Wing" : "Ship",
    "Snowspeeder" : "Ship",
    "Power Converter" : "Part"
}

product_categories_generated = {}

all_products = {order[PRODUCT_ORDER_POSITION] for order in orders}
all_categories = set(product_categories.values())

customer_products_ordered = {}

customer_summaries = {}
SUMMARY_CUSTOMER_NAME = "customerName"
SUMMARY_TOTAL_SPENT = "totalSpent"
SUMMARY_CLASSIFICATION = "classification"

customers_by_category = {}
revenue_by_category = {}

def process_orders():
    for order in orders:
        customer = order[CUSTOMER_ORDER_POSITION]
        product = order[PRODUCT_ORDER_POSITION]
        price = order[PRICE_ORDER_POSITION]
        category = order[CATEGORY_ORDER_POSITION]

        # Update customer purchases.
        purchase_list = customer_products_ordered.get(customer, list())
        purchase_list.append(product)
        customer_products_ordered[customer] = purchase_list

        # Update customer summary
        summary = customer_summaries.get(customer, {SUMMARY_CUSTOMER_NAME: customer,
                                                          SUMMARY_TOTAL_SPENT: 0,
                                                          SUMMARY_CLASSIFICATION: "Unclassified"})
        summary[SUMMARY_TOTAL_SPENT] = summary[SUMMARY_TOTAL_SPENT] + price
        customer_summaries[customer] = summary

        # Populate category set
        category_set = customers_by_category.get(category, set())
        category_set.add(customer)
        customers_by_category[category] = category_set
        product_categories_generated[product] = category

def summarize_customers():
    for customer, summary in customer_summaries.items():
        if summary[SUMMARY_TOTAL_SPENT] > 10000:
            summary[SUMMARY_CLASSIFICATION] = "High"
        elif summary[SUMMARY_TOTAL_SPENT] > 5000:
            summary[SUMMARY_CLASSIFICATION] = "Medium"
        else:
            summary[SUMMARY_CLASSIFICATION] = "Low"

def sort_spenders():
    summaries = customer_summaries.items()
    sorted_summaries = sorted(summaries, key=lambda item: item[1][SUMMARY_TOTAL_SPENT], reverse = True)
    top_3_customers = []
    for summary in sorted_summaries:
        top_3_customers.append(summary[1][SUMMARY_CUSTOMER_NAME])
        if len(top_3_customers) == 3:
            return top_3_customers

def calculate_revenue_by_product():
    for order in orders:
        category = order[CATEGORY_ORDER_POSITION]
        currentTotal = revenue_by_category.get(category, 0)
        currentTotal += order[PRICE_ORDER_POSITION]
        revenue_by_category[category] = currentTotal

print("All categories: ", all_categories, "\n")

process_orders()
print("Products ordered by customer:")
for key, value in customer_products_ordered.items():
    print(f"{key}: {value}")
print("")

print("Product / category mapping:")
for key, value in product_categories_generated.items():
    print(f"{key}: {value}")
print("")

print("Unique products: ", all_products, "\n")
print("Customers by category:")
for key, value in customers_by_category.items():
    print(f"{key}: {value}")
print("")

summarize_customers()
print("Customer summaries: ")
for key, value in customer_summaries.items():
    print(f"{key}: {value}")
print("")

top_spenders = sort_spenders()
print ("Top 3 Spenders are: ", top_spenders, "\n")

calculate_revenue_by_product()
print("Revenue by category:", revenue_by_category, "\n")
print("Full product set: ", all_products, "\n")

weapon_buyers = {order[CUSTOMER_ORDER_POSITION] for order in orders if order[CATEGORY_ORDER_POSITION] == "Weapon"}
print("Weapon buyers:", weapon_buyers, "\n")

multiple_category_buyers = customers_by_category["Weapon"].intersection(customers_by_category["Ship"])
print("Buyers of both weapons and ships:", multiple_category_buyers, "\n")

multiple_category_buyers.update(customers_by_category["Weapon"].intersection(customers_by_category["Parts"]))
multiple_category_buyers.update(customers_by_category["Ship"].intersection(customers_by_category["Parts"]))
print ("Buyers from multiple categories:", multiple_category_buyers, "\n")
