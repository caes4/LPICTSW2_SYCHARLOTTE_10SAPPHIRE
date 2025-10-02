from pyscript import display
#Restaurant Ordering System using Python Data Types

#String Data Types
restaurant_name = "Mamma Mia"
owner_name = "Charlotte Sy"

#Integer Data Types
year_since = 2025

#Float Data Types
tax_rate = 0.08 

#Boolean Data Types
has_delivery = True
is_dine_in = True
is_takeaway = False

#List Data Types
product_name = ["Lasagna", "Carbonara", "Chicken Alfredo"]
beverages = [ "Iced Tea", "Water", "Mango Shake"]

#Tuple Data Types
business_hours = ("6:00 AM", "12:00 AM")

#Dictionary Data Types
menu = {
    "Lasagna": 150.00,
    "Carbonara": 120.00,
    "Chicken Alfredo": 180.00,
    "Iced Tea": 50.00,
    "Water": 20.00,
    "Mango Shake": 150.00
}

#Set Data Types
common_allergens = {"nuts", "dairy", "gluten",}

#Displaying restaurant information
display(restaurant_name, target="name1")
display(f"Owner: {owner_name}", target="owner")
display(f"Since {year_since}", target="since")
display(f"Menu Pricelist", target="heading1")

#Display menu items
display(product_name[0], target="prod1")
display(f"₱{menu['Lasagna']:.2f}", target="price1")

display(product_name[1], target="prod2")
display(f"₱{menu['Carbonara']:.2f}", target="price2")

display(product_name[2], target="prod3")
display(f"₱{menu['Chicken Alfredo']:.2f}", target="price3")

display(beverages[0], target="prod4")
display(f"₱{menu['Iced Tea']:.2f}", target="price4")

display(beverages[1], target="prod5")
display(f"₱{menu['Water']:.2f}", target="price5")

display(beverages[2], target="prod6")
display(f"₱{menu['Mango Shake']:.2f}", target="price6")


#Display additional information
display(f"Open: {business_hours[0]} - {business_hours[1]}", target="openingHours")

#Display order type
display(f"Dine-in Available", target="orderType")