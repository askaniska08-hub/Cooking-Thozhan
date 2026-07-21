n = 156

print("="*n)

print("🍛🍛 Welcome to COOKING THOZHAN 🍛🍛 ".center(n))
print("No idea what to cook today?".center(n))
print("Why fear when your THOZHAN is here!\n".center(n))

print("="*n)

print("\nITEMS YOU MIGHT HAVE 🧺🧺 :")

print("\n🥕 VEGETABLES")
vegetables = ["Onion","Tomato","Potato","Ginger","Garlic","Green Chilli","Carrot","Cabbage","Beans","Capsicum","Mushroom","Coconut","Lemon","Brinjal"]
for i in range (len(vegetables)):
    print(f"{i+1}. {vegetables[i]}")

print("\n\n🌿 HERBS and FLAVOURINGS")
hf = ["Curry Leaves","Coriander Leaves","Dry Red Chilli","Tamarind","Mustard","Cumin","Asafoetida"]
print("1.Curry Leaves (Kariveppilai)")
print("2.Coriander Leaves (Kothamalli)")
print("3.Dry Red Chilli (Kaaintha sivappu milagai)")
print("4.Tamarind (Puli)") 
print("5.Mustard (Kadugu)")


print("\n\n🍚 ESSENTIALS and STAPLES")
es=["Rice","Rava","Semiya","Pasta","Noodles","Salt","White sugar","Jaggery","Oil","Wheat Flour","Maida"]
for i in range (len(es)):
    print(f"{i+1}. {es[i]}")

print("\n\n🫘 DAL VARIETIES")
dal = ["Toor Dal","Urad Dal","Bengal Gram","Channa"]
print("1.Toor Dal (Thuvaram Paruppu)")
print("2.Urad Dal (Ulundham Paruppu)")
print("3.Bengal Gram (Kadalai Paruppu)")
print("4.Channa (Chickpeas)")

print("\n\n🐮 DAIRY PRODUCTS")
dairy = ["Milk","Curd","Ghee","Butter","Cheese","Paneer"]
for i in range (len(dairy)):
    print(f"{i+1}. {dairy[i]}")

print("\n\n🥚 Egg\n")

print("."*n)



recipes = {

    # 🍚 RICE DISHES
    "Tomato Rice": {"must": ["Rice"], "ingredients": ["Rice", "Tomato", "Onion"]},
    "Lemon Rice": {"must": ["Rice"], "ingredients": ["Rice", "Lemon"]},
    "Tamarind Rice": {"must": ["Rice"], "ingredients": ["Rice", "Tamarind"]},
    "Curry Leaves Rice": {"must": ["Rice"], "ingredients": ["Rice", "Curry Leaves"]},
    "Coconut Rice": {"must": ["Rice"], "ingredients": ["Rice", "Coconut"]},
    "Capsicum Rice": {"must": ["Rice", "Capsicum"], "ingredients": ["Rice", "Capsicum", "Onion", "Tomato"]},
    "Curd Rice": {"must": ["Rice", "Curd"], "ingredients": ["Rice", "Curd"]},
    "Rasam Rice": {"must": ["Rice"], "ingredients": ["Rice", "Tomato", "Tamarind", "Pepper"]},
    "Sambar Rice": {"must": ["Rice", "Toor Dal"], "ingredients": ["Rice", "Toor Dal", "Tomato", "Tamarind"]},
    "Dal Rice": {"must": ["Rice", "Toor Dal"], "ingredients": ["Rice", "Toor Dal", "Onion", "Tomato"]},
    "Ghee Rice": {"must": ["Rice", "Ghee"], "ingredients": ["Rice", "Ghee", "Onion", "Tomato", "Chilli"]},
    "Vegetable Rice": {"must": ["Rice"], "ingredients": ["Rice", "Carrot", "Beans", "Capsicum", "Onion", "Tomato"]},
    "Potato Rice": {"must": ["Rice", "Potato"], "ingredients": ["Rice", "Potato", "Onion", "Tomato"]},
    "Mushroom Rice": {"must": ["Rice", "Mushroom"], "ingredients": ["Rice", "Mushroom", "Onion", "Tomato"]},
    "Vegetable Pulao": {"must": ["Rice"], "ingredients": ["Rice", "Carrot", "Beans", "Potato", "Onion", "Tomato"]},
    "Biriyani": {"must": ["Rice"], "ingredients": ["Rice", "Onion", "Tomato", "Chilli", "Curd", "Pepper"]},
    "Vegetable Biriyani": {"must": ["Rice"], "ingredients": ["Rice", "Onion", "Tomato", "Carrot", "Beans", "Potato"]},
    "Mushroom Biriyani": {"must": ["Rice", "Mushroom"], "ingredients": ["Rice", "Mushroom", "Onion", "Tomato"]},
    "Egg Biriyani": {"must": ["Rice", "Egg"], "ingredients": ["Rice", "Egg", "Onion", "Tomato"]},
    "Egg Fried Rice": {"must": ["Rice", "Egg"], "ingredients": ["Rice", "Egg", "Onion"]},
    "Vegetable Fried Rice": {"must": ["Rice"], "ingredients": ["Rice", "Carrot", "Beans", "Capsicum"]},
    "Mushroom Fried Rice": {"must": ["Rice", "Mushroom"], "ingredients": ["Rice", "Mushroom", "Onion"]},
    "Milk Rice": {"must": ["Rice", "Milk"], "ingredients": ["Rice", "Milk"]},

    # 🌅 BREAKFAST
    "Rava Upma": {"must": ["Rava"], "ingredients": ["Rava", "Onion"]},
    "Vegetable Upma": {"must": ["Rava"], "ingredients": ["Rava", "Onion", "Carrot", "Beans"]},
    "Semiya Upma": {"must": ["Semiya"], "ingredients": ["Semiya", "Onion"]},
    "Curd Semiya": {"must": ["Semiya", "Curd"], "ingredients": ["Semiya", "Curd"]},
    "Chapathi": {"must": ["Wheat Flour"], "ingredients": ["Wheat Flour"]},
    "Poori": {"must": ["Wheat Flour"], "ingredients": ["Wheat Flour"]},
    "Parotta": {"must": ["Maida"], "ingredients": ["Maida"]},
    "Momos": {"must": ["Maida"], "ingredients": ["Maida", "Cabbage", "Carrot"]},

    # 🍝 PASTA & NOODLES
    "Pink Sauce Pasta": {"must": ["Pasta","Milk","Tomato"],"ingredients": ["Pasta", "Milk", "Tomato", "Onion", "Cheese", "Butter"]},
    "White Sauce Pasta": {"must": ["Pasta","Milk","Butter"],"ingredients": ["Pasta", "Milk", "Butter", "Cheese"]},
    "Vegetable Pasta": {"must": ["Pasta"], "ingredients": ["Pasta", "Tomato", "Onion", "Capsicum"]},
    "Cheese Pasta": {"must": ["Pasta", "Cheese"], "ingredients": ["Pasta", "Cheese"]},
    "Egg Pasta": {"must": ["Pasta", "Egg"], "ingredients": ["Pasta", "Egg", "Onion"]},
    "Egg Stir Fried Pasta": {"must": ["Pasta", "Egg"], "ingredients": ["Pasta", "Egg", "Onion"]},
    "Noodles": {"must": ["Noodles"], "ingredients": ["Noodles", "Onion"]},
    "Vegetable Noodles": {"must": ["Noodles"], "ingredients": ["Noodles", "Onion", "Carrot", "Beans", "Capsicum"]},
    "Egg Noodles": {"must": ["Noodles", "Egg"], "ingredients": ["Noodles", "Egg", "Onion", "Carrot", "Capsicum"]},
    "Egg Noodle Soup": {"must": ["Noodles", "Egg"], "ingredients": ["Noodles", "Egg"]},

    # 🥚 EGG DISHES
    "Omelette": {"must": ["Egg"], "ingredients": ["Egg", "Onion"]},
    "Masala Omelette": {"must": ["Egg"], "ingredients": ["Egg", "Onion", "Tomato"]},
    "Egg Bhurji": {"must": ["Egg"], "ingredients": ["Egg", "Onion", "Tomato"]},
    "Egg Mushroom Bhurji": {"must": ["Egg", "Mushroom"], "ingredients": ["Egg", "Mushroom", "Onion"]},
    "Egg Masala": {"must": ["Egg"], "ingredients": ["Egg", "Onion", "Tomato"]},
    "Egg Curry": {"must": ["Egg"], "ingredients": ["Egg", "Tomato", "Onion"]},
    "Boiled Egg": {"must": ["Egg"], "ingredients": ["Egg"]},

    # 🍲 CURRIES & GRAVIES
    "Sambar": {"must": ["Toor Dal"], "ingredients": ["Toor Dal", "Tomato", "Tamarind"]},
    "Tomato Rasam": {"must": ["Tomato"], "ingredients": ["Tomato", "Tamarind"]},
    "Channa Gravy": {"must": ["Channa"], "ingredients": ["Channa", "Onion", "Tomato"]},
    "Vegetable Kurma": {"must": ["Potato"], "ingredients": ["Potato", "Carrot", "Beans", "Coconut"]},
    "Potato Masala": {"must": ["Potato"], "ingredients": ["Potato", "Onion", "Tomato", "Chilli"]},
    "Mushroom Masala": {"must": ["Mushroom"], "ingredients": ["Mushroom", "Onion", "Tomato"]},
    "Capsicum Masala": {"must": ["Capsicum"], "ingredients": ["Capsicum", "Onion", "Tomato"]},
    "Paneer Butter Masala": {"must": ["Paneer"], "ingredients": ["Paneer", "Tomato", "Butter"]},
    "Paneer Masala": {"must": ["Paneer"], "ingredients": ["Paneer", "Tomato"]},
    "Paneer Bhurji": {"must": ["Paneer"], "ingredients": ["Paneer", "Tomato", "Onion"]},

    # 🥬 PORIYAL & FRIES
    "Potato Fry": {"must": ["Potato"], "ingredients": ["Potato"]},
    "Beans Poriyal": {"must": ["Beans"], "ingredients": ["Beans", "Coconut"]},
    "Carrot Poriyal": {"must": ["Carrot"], "ingredients": ["Carrot", "Coconut"]},
    "Cabbage Poriyal": {"must": ["Cabbage"], "ingredients": ["Cabbage", "Onion"]},
    "Mushroom Fry": {"must": ["Mushroom"], "ingredients": ["Mushroom", "Onion"]},
    "Capsicum Fry": {"must": ["Capsicum"], "ingredients": ["Capsicum", "Onion"]},
    "Brinjal Fry": {"must": ["Brinjal"], "ingredients": ["Brinjal"]},

    # 🫓 KOTHU ITEMS
    "Kothu Parotta": {"must": ["Maida"], "ingredients": ["Maida", "Egg", "Onion", "Tomato"]},
    "Kothu Chapathi": {"must": ["Wheat Flour"], "ingredients": ["Wheat Flour", "Egg", "Onion", "Tomato"]},

    # 🫘 DAL & SNACKS
    "Channa (Sundal)": {"must": ["Channa"], "ingredients": ["Channa", "Coconut"]},
    "Paruppu Vada": {"must": ["Bengal Gram"], "ingredients": ["Bengal Gram", "Onion"]},
    "Ulundhu Vada": {"must": ["Urad Dal"], "ingredients": ["Urad Dal", "Onion"]},

    # 🥥 CHUTNEYS
    "Tomato Chutney": {"must": ["Tomato"], "ingredients": ["Tomato", "Onion"]},
    "Onion Chutney": {"must": ["Onion"], "ingredients": ["Onion"]},
    "Coconut Chutney": {"must": ["Coconut"], "ingredients": ["Coconut"]},
    "Garlic Chutney": {"must": ["Garlic"], "ingredients": ["Garlic"]},
    "Peanut Chutney": {"must": ["Peanut"], "ingredients": ["Peanut"]},

    # 🍲 SOUPS
    "Tomato Soup": {"must": ["Tomato"], "ingredients": ["Tomato"]},
    "Carrot Soup": {"must": ["Carrot"], "ingredients": ["Carrot"]},
    "Vegetable Soup": {"must": ["Carrot"], "ingredients": ["Carrot", "Beans", "Cabbage"]},
    "Egg Soup": {"must": ["Egg"], "ingredients": ["Egg", "Onion", "Tomato", "Chilli", "Pepper", "Cornstarch"]},

    # 🍮 SWEETS
    "Milk Payasam": {"must": ["Milk", "Rice"], "ingredients": ["Milk", "Rice"]},
    "Semiya Payasam": {"must": ["Milk", "Semiya"], "ingredients": ["Milk", "Semiya"]},
    "Sweet Pongal": {"must": ["Rice", "Jaggery"], "ingredients": ["Rice", "Jaggery"]},
}



available_ingredients = []

n = int(input("\nHow many ingredients do you have? "))

for i in range(n):
    ingredient = input(f"Enter ingredient {i+1}: ").title()
    available_ingredients.append(ingredient)

available_ingredients.extend(["Salt", "Oil", "Water"])


print("\n🍛 Dishes you can try:")

matches_list = []

# Find matching recipes
for dish, details in recipes.items():

    must = details["must"]
    ingredients = details["ingredients"]

    # Skip if compulsory ingredients are missing
    if not all(item in available_ingredients for item in must):
        continue

    matched = 0

    for ingredient in ingredients:
        if ingredient in available_ingredients:
            matched += 1

    percentage = (matched / len(ingredients)) * 100
    matches_list.append((percentage, dish))

# Sort from highest percentage to lowest
matches_list.sort(reverse=True)

count = len(matches_list)
if count == 0:
    print(f"\n😔 Sorry! Let's try with some more ingredients...\n")
elif count == 1:
    print(f"\n🎉 We found {count} dish for you!\n")
else:
    print(f"\n🎉 We found {count} dishes for you!\n")

for percentage, dish in matches_list:
    if percentage == 100:
        print(f"⭐⭐⭐⭐⭐ {dish} ({percentage:.0f}% Match)")


for percentage, dish in matches_list:
    if 60 <= percentage < 100:
        print(f"⭐⭐ {dish} ({percentage:.0f}% Match)")

print("." * 156)
print("\n🍽️ PICK YOUR FAVOURITE DISH AND RELISH!!! 😋")
