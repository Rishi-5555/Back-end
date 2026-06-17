# Task 1
caption = input("Enter your Instagram caption: ")
print("First 10 characters:", caption[:10])

# Task 2
def extract_artist(song_title):
    dash_index = song_title.index("-")
    return song_title[dash_index + 1:].strip()

print(extract_artist("Shape of You - Ed Sheeran"))

# Task 3
def reverse_message(message):
    reversed_text = ""

    for char in message:
        reversed_text = char + reversed_text

    return reversed_text

print(reverse_message("WhatsApp"))

# Task 4
description = "Premium Wireless Bluetooth Headphones with Noise Cancellation"

words = description.split()

print("First Word:", words[0])
print("Last Word:", words[-1])
print("Total Words:", len(words))

# Task 5
def mask_phone_number(phone):
    return "******" + phone[-4:]

print(mask_phone_number("9876543210"))