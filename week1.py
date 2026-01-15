# Name: Diksha Gaikwad
# Project: Personal Information Program
# Description: Stores personal details, takes user input,
# validates input, and displays formatted output.

# -------------------------------
# Step 1: Welcome message
# -------------------------------

print("=" * 40)
print("WELCOME TO THE PERSONAL INFO PROGRAM".center(40))
print("=" * 40)

# -------------------------------
# Step 2: Store static information
# -------------------------------

name = "Diksha Gaikwad"     # Name of the person
age = 21                  # Age (integer)
city = "Pune"              # City name
hobby = "Learning AI"      # Hobby

# -------------------------------
# Step 3: Get user input with validation
# -------------------------------

favorite_food = input("Enter your favorite food: ").strip()
if favorite_food == "":
    favorite_food = "Not provided"

favorite_color = input("Enter your favorite color: ").strip()
if favorite_color == "":
    favorite_color = "Not provided"

# -------------------------------
# Step 4: Calculate age in months
# -------------------------------

age_in_months = age * 12

# -------------------------------
# Step 5: Display information
# -------------------------------

print("\n----------------------------------------")
print("PERSONAL INFORMATION")
print("----------------------------------------")

print(f"Name           : {name.upper()}")
print(f"Age            : {age} years ({age_in_months} months)")
print(f"City           : {city.title()}")
print(f"Hobby          : {hobby.capitalize()}")

print("\n----------------------------------------")
print("USER PREFERENCES")
print("----------------------------------------")

print(f"Favorite Food  : {favorite_food.title()}")
print(f"Favorite Color : {favorite_color.title()}")

# -------------------------------
# Step 6: Goodbye message
# -------------------------------

print("\n" + "=" * 40)
print("THANK YOU FOR USING THE PROGRAM".center(40))
print("GOODBYE 👋".center(40))
print("=" * 40)
