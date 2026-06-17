# Task 1
food_apps = ["Zomato", "Swiggy", "Domino's", "McDonald's", "Pizza Hut"]

for app in food_apps:
    print(app)

# Task 2
user_bio = "Music lover | Foodie | Traveller"

count = 0

for char in user_bio:
    if char != " ":
        count += 1

print("Number of characters (excluding spaces):", count)

# Task 3
fav_movies = ["Inception", "Interstellar", "3 Idiots"]

for movie in fav_movies:
    print(movie.upper())

# Task 4
word = input("Enter a word: ")

for char in word:
    if (char == 'a' or char == 'e' or char == 'i' or
        char == 'o' or char == 'u' or
        char == 'A' or char == 'E' or char == 'I' or
        char == 'O' or char == 'U'):
        print(char)