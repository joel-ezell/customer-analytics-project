customers = ["Han Solo", "Chewbacca", "Leia Organa", "Luke Skywalker", "Obi-Wan Kenobi"]
orders = [
    ("Han Solo", "Blaster", 200, "Weapon"),
    ("Han Solo", "Falcon", 10000, "Ship"),
    ("Chewbacca", "Crossbow Blaster, 300, "Weapon"),
    ("Luke Skywalker", "Power Converter", 20, "Parts"),
    ("Luke Skywalker", "X-Wing", 4000, "Ship"),
    ("Han Solo", "Accelerateration Couch", 400, "Parts"),
    ("Leia Organa", "Y-Wing", 5000, "Ship"),
    ("Han Solo", "Hyperdrive", 1000, "Parts"),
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

all_products = {order[PRODUCT_ORDER_POSITION] for order in orders}
all_categories = set(product_categories.values())

customer_products_ordered = {}
customer_summaries_tuple = {}
SUMMARY_NAME_POSITION = 0
SUMMARY_TOTAL_SPENT_POSITION = 1
SUMMARY_CLASSIFICATION_POSITION = 2

customer_summaries = {}
SUMMARY_CUSTOMER_NAME = "customerName"
SUMMARY_TOTAL_SPENT = "totalSpent"
SUMMARY_CLASSIFICATION = "classification"

high_value_customers = set()
moderate_value_customers = set()
low_value_customers = set()
revenue_by_category = {}

def process_orders():
    for order in orders:
        customer = order[CUSTOMER_ORDER_POSITION]
        # Update customer purchases.
        purchase_list = customer_products_ordered.get(customer, list())
        purchase_list.append(order[PRODUCT_ORDER_POSITION])
        customer_products_ordered[customer] = purchase_list

        # Update customer summary - tuple
        summary = customer_summaries_tuple.get(customer, (customer, 0, ""))
        currentTotal = summary[SUMMARY_TOTAL_SPENT_POSITION]
        currentTotal += order[PRICE_ORDER_POSITION]
        new_summary = (customer, currentTotal, "")
        customer_summaries_tuple[customer] = new_summary

        # Update customer summary - dict
        summary = customer_summaries.get(customer, {SUMMARY_CUSTOMER_NAME: customer,
                                                          SUMMARY_TOTAL_SPENT: 0,
                                                          SUMMARY_CLASSIFICATION: "Unclassified"})
        summary[SUMMARY_TOTAL_SPENT] = summary[SUMMARY_TOTAL_SPENT] + order[PRICE_ORDER_POSITION]
        customer_summaries[customer] = summary

def summarize_customers_tuple():
    for customer, summary in customer_summaries_tuple.items():
        if summary[SUMMARY_TOTAL_SPENT_POSITION] > 10000:
            high_value_customers.add(customer)
            new_summary = (summary[SUMMARY_NAME_POSITION], summary[SUMMARY_TOTAL_SPENT_POSITION], "High")
            customer_summaries_tuple[customer] = new_summary
        elif summary[SUMMARY_TOTAL_SPENT_POSITION] > 5000:
            moderate_value_customers.add(customer)
            new_summary = (summary[SUMMARY_NAME_POSITION], summary[SUMMARY_TOTAL_SPENT_POSITION], "Moderate")
            customer_summaries_tuple[customer] = new_summary
        else:
            low_value_customers.add(customer)            
            new_summary = (summary[SUMMARY_NAME_POSITION], summary[SUMMARY_TOTAL_SPENT_POSITION], "Low")
            customer_summaries_tuple[customer] = new_summary

def summarize_customers():
    for customer, summary in customer_summaries.items():
        if summary[SUMMARY_TOTAL_SPENT] > 10000:
            high_value_customers.add(customer)
            summary[SUMMARY_CLASSIFICATION] = "High"
        elif summary[SUMMARY_TOTAL_SPENT] > 5000:
            moderate_value_customers.add(customer)
            summary[SUMMARY_CLASSIFICATION] = "Medium"
        else:
            low_value_customers.add(customer)            
            summary[SUMMARY_CLASSIFICATION] = "Low"

def calculate_revenue_by_product():
    for order in orders:
        category = order[CATEGORY_ORDER_POSITION]
        currentTotal = revenue_by_category.get(category, 0)
        currentTotal += order[PRICE_ORDER_POSITION]
        revenue_by_category[category] = currentTotal

print("All categories: ", all_categories)

process_orders()
print("Products ordered by customer:\n", customer_products_ordered)
print("Product / category mapping:", product_categories)

summarize_customers()
print("Unique customers", all_products)
print("High value: ", high_value_customers)
print("Moderate value: ", moderate_value_customers)
print("Low value: ", low_value_customers)
print("Customer summaries: ", customer_summaries)

calculate_revenue_by_product()
print("Revenue by category:", revenue_by_category)
print("Full product set: ", all_products)

weapon_buyers = {order[CUSTOMER_ORDER_POSITION] for order in orders if order[CATEGORY_ORDER_POSITION] == "Weapon"}
print("Weapon buyers:", weapon_buyers)
