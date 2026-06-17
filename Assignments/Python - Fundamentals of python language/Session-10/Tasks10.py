# Task 1
fav_apps = ('Instagram', 'Zomato', 'Spotify', 'WhatsApp', 'Flipkart')
print(fav_apps)

# Task 2
print("2nd app:", fav_apps[1])
print("4th app:", fav_apps[3])

# Task 3
# fav_apps[0] = 'YouTube'  # Error: tuples are immutable
# Tuples cannot be modified after creation.

# Task 4
print(fav_apps[1:4])

# Task 5
new_apps = ('ChatGPT', 'Amazon')
all_apps = fav_apps + new_apps

print(all_apps)