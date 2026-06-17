# Task 1
my_playlist = {
    "Song A": 3.5,
    "Song B": 4.2,
    "Song C": 2.8
}
print(my_playlist)

# Task 2
my_playlist["Song D"] = 5.0
my_playlist["Song B"] = 4.5
print(my_playlist)

# Task 3
def display_friends(friends_dict):
    for username, followers in friends_dict.items():
        print(f"{username}: {followers} followers")

friends = {
    "rahul": "2.3K",
    "priya": "1.8K",
    "arjun": "5.1K"
}
display_friends(friends)

# Task 4
food_order = {'Pizza': 2, 'Burger': 1, 'Fries': 3}

print("Food items:", food_order.keys())
print("Quantities:", food_order.values())

for item, qty in food_order.items():
    print(item, ":", qty)

# Task 5
def update_cart(cart, item, qty):
    cart[item] = qty
    return cart

cart = {"Laptop": 1, "Mouse": 2}

cart = update_cart(cart, "Keyboard", 1)
cart = update_cart(cart, "Mouse", 3)

print(cart)