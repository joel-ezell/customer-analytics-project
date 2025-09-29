customers = ["Han Solo", "Leia Organa", "Luke Skywalker", "Anakin Skywalker", "Obi-Wan Kenobi"]
orders = [
    ("Han Solo", "Blaster", 200, "Weapon"),
    ("Han Solo", "Falcon", 10000, "Ship"),
    ("Han Solo", "Hyperdrive", 1000, "Parts"),
    ("Leia Organa", "Y-Wing", 5000, "Ship"),
    ("Luke Skywalker", "Lightsaber", 1000, "Weapon"),
    ("Luke Skywalker", "X-Wing", 4000, "Ship"),
    ("Luke Skywalker", "Snowspeeder", 3000, "Ship"),
    ("Luke Skywalker", "Power Converter", 20, "Parts")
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

products = {
    "Blaster" : "Weapon",
    "Lightsaber" : "Weapon",
    "Falcon" : "Ship",
    "X-Wing" : "Ship",
    "Y-Wing" : "Ship",
    "Snowspeeder" : "Ship"
}

all_products = {order[PRODUCT_ORDER_POSITION] for order in orders}
all_categories = {order[CATEGORY_ORDER_POSITION] for order in orders}
customer_summary = {}
high_value_customers = set()
moderate_value_customers = set()
low_value_customers = set()
revenue_by_category = {}

def calculate_customer_value():
    amounts_spent = {}
    for order in orders:
        customer = order[CUSTOMER_ORDER_POSITION]
        # all_customers.add(customer)
        currentTotal = amounts_spent.get(customer, 0)
        currentTotal += order[PRICE_ORDER_POSITION]
        amounts_spent[customer] = currentTotal
    print(amounts_spent)

    for customer, amount in amounts_spent.items():
        if amount > 10000:
            high_value_customers.add(customer)
        elif amount > 5000:
            moderate_value_customers.add(customer)
        else:
            low_value_customers.add(customer)

def calculate_revenue_by_product():
    for order in orders:
        category = order[CATEGORY_ORDER_POSITION]
        currentTotal = revenue_by_category.get(category, 0)
        currentTotal += order[PRICE_ORDER_POSITION]
        revenue_by_category[category] = currentTotal

calculate_customer_value()
print("Unique customers", all_products)
print("High value: ", high_value_customers)
print("Moderate value: ", moderate_value_customers)
print("Low value: ", low_value_customers)

calculate_revenue_by_product()
print("Revenue by category:", revenue_by_category)
print("Full product set: ", all_products)