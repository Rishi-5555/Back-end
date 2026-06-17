# Task 1
def calculate_total(price, quantity):
    return price * quantity

print(calculate_total(120, 3))

# Task 2
def format_username(username, prefix='user_'):
    return prefix + username

print(format_username("rahul"))
print(format_username("rahul", "admin_"))

# Task 3
def book_movie_ticket(movie_name, seat_type='Regular', snacks=None):
    print("Movie:", movie_name, "| Seat:", seat_type, "| Snacks:", snacks)

book_movie_ticket("Jawan")
book_movie_ticket(movie_name="Pathaan", seat_type="VIP", snacks="Popcorn")
book_movie_ticket("Jawan", snacks="Nachos", seat_type="VIP")

# Task 4
def apply_coupon(amount, coupon_code=None):
    if coupon_code == "SAVE10":
        return amount * 0.9
    return amount

print(apply_coupon(1000))
print(apply_coupon(1000, "SAVE10"))