# Task 1
fruits = ['Apple', 'Banana', 'Mango', 'Orange']

for fruit in fruits:
    if fruit == 'Banana':
        continue
    print(fruit)

# Task 2
foods = ['Pizza', 'Burger', 'Pasta', 'Sandwich', 'Burger King']

for food in foods:
    if food == 'Burger King':
        print("Found Burger King, stopping search.")
        break
    print(food)

# Task 3
playlists = ['Chill Vibes', 'Workout', 'Focus', 'Party']

for playlist in playlists:
    if playlist == 'Focus':
        pass
    else:
        print(playlist)

# Task 4
messages = ['Hi', 'Spam', 'Hello', 'Spam', 'How are you?']

for message in messages:
    if message == 'Spam':
        continue

    if message == 'How are you?':
        print("Found 'How are you?', stopping.")
        break

    print(message)