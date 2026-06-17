# Task 1
def get_discounted_price(price, discount_percent):
    return price - (price * discount_percent / 100)

print(get_discounted_price(500, 10))

# Task 2
def format_follower_count(n):
    if n >= 1000000:
        return f"{n/1000000:.1f}M"
    elif n >= 1000:
        return f"{n/1000:.1f}K"
    else:
        return str(n)

print(format_follower_count(1500))
print(format_follower_count(1200000))

# Task 3
durations = [3, 5, 7, 10]
print(list(map(lambda x: x * 60, durations)))

# Task 4
products = ['Mobile', 'Mouse', 'Laptop', 'Monitor', 'Keyboard']
print(list(filter(lambda x: x.startswith('M'), products)))

# Task 5
from functools import reduce

prices = [120, 80, 150, 60]
print(reduce(lambda a, b: a + b, prices))