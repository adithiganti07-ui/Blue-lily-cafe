import streamlit as st
from PIL import Image
import pandas as pd
import mysql.connector as mc
import module1 as m1
import base64
import os

# MySQL Connection Setup
mycon = mc.connect(user="adithi", host="localhost", passwd="adithi123", database="cafe")
cur = mycon.cursor()
col1,col2=st.columns([10,1])
with col2:
    if st.button("cart"):
        st.switch_page("pages/Cart.py")
image_path = "D:\\Python312\\pages\\cafe2menupage.jpg"
image_data =m1.load_image(image_path)

# Set background image if loaded successfully
if image_data:
    st.markdown(
        f"""
        <style>
        .stApp {{
            background-image: url("data:image/jpeg;base64,{image_data}");
            background-size: cover;
            background-repeat: no-repeat;
            background-position: center;
        }}
        </style>
        """,
        unsafe_allow_html=True
    )
else:
    st.write("Background image could not be loaded. Please check the file path.")
# Function to add items to the database

# Display Header
st.header("Our Menu")

# Coffee Menu Section
st.subheader("Coffee")
data_c = {"Coffee": ["Espresso", "Americano", "Latte", "Cappuccino", "Mocha",
                     "White Chocolate Mocha", "Cold Brew", "Irish Coffee", "Affogato", "Macchiato"],
          "Prices": [120, 150, 180, 180, 220, 250, 200, 300, 200, 180],
          "Descriptions": [
              'Strong, rich coffee shot',
              'Espresso diluted with hot water',
              'Espresso with steamed milk and a light foam',
              'Equal parts espresso, steamed milk, and foam',
              'Espresso with chocolate syrup and steamed milk',
              'Espresso blended with white chocolate syrup and steamed milk, topped with whipped cream',
              'Coffee steeped in cold water for a smooth, rich flavor',
              'Coffee with whiskey and topped with cream',
              'A scoop of vanilla ice cream topped with a shot of hot espresso',
              'Espresso with a small amount of steamed milk and foam']}
dfc = pd.DataFrame(data_c)

for index, row in dfc.iterrows():
    col1, col2, col3 = st.columns([4, 1, 1])  # Adding a third column for the button
    with col1:
        st.write("----")
        st.subheader(f"{row['Coffee']}:")
        st.write(f"{row['Descriptions']}")
        st.write(f"Price: ₹{row['Prices']}")
    with col2:
        st.write("\n")
        st.write("\n")
        st.write("\n")
        st.write("\n")
        st.write("\n")
        st.write("\n")
        quantityc = st.selectbox("", list(range(0, 31)), key=f"coffee_{index}")  # Select quantity
    with col3:
        st.write("\n")
        st.write("\n")
        st.write("\n")
        st.write("\n")
        st.write("\n")
        st.write("\n")
        st.write("\n")
        st.write("\n")
        if st.button("Add to Cart", key=f"cart_c_{index}"):
            m1.add_to_cart(row['Coffee'], quantityc, row['Prices'], "Coffee")

st.write("---")

# Tea Menu Section
st.subheader("Tea")
data_t = {"Teas": ["Ginger Tea", "Earl Grey", "Green Tea", "Chai Latte", "Chamomile Tea", "Peppermint Tea",
                   "Oolong Tea", "Jasmine Tea", "Iced Matcha", "Masala Chai"],
          "Prices": [300, 350, 350, 450, 300, 300, 350, 350, 450, 400],
          "Descriptions": [
              "Spicy, aromatic beverage",
              "Black tea with a hint of bergamot",
              "Light and refreshing green tea",
              "Spiced tea with steamed milk",
              "Soothing herbal tea with a light, floral flavor",
              "Refreshing herbal tea with a cool peppermint flavor",
              "Traditional Chinese tea with a distinctive floral and fruity taste",
              "Green tea infused with fragrant jasmine blossoms",
              "Chilled matcha green tea with a hint of sweetness",
              "Spiced black tea brewed with a blend of aromatic spices"]}
dft = pd.DataFrame(data_t)

for index, row in dft.iterrows():
    col1, col2, col3 = st.columns([4, 1, 1])
    with col1:
        st.write("----")
        st.subheader(f"{row['Teas']}:")
        st.write(f"{row['Descriptions']}")
        st.write(f"Price: ₹{row['Prices']}")
    with col2:
        st.write("\n")
        st.write("\n")
        st.write("\n")
        st.write("\n")
        st.write("\n")
        st.write("\n")
        quantityt = st.selectbox("", list(range(0, 31)), key=f"tea_{index}")
    with col3:
        st.write("\n")
        st.write("\n")
        st.write("\n")
        st.write("\n")
        st.write("\n")
        st.write("\n")
        st.write("\n")
        st.write("\n")
        if st.button("Add to Cart", key=f"cart_t_{index}"):
            m1.add_to_cart(row['Teas'], quantityt, row['Prices'], "Tea")

st.write("---")

# Pastries Menu Section
st.subheader("Pastries")
data_p = {"Pastries": [
    "Croissant", "Hazelnut Chocolate Croissant", "Chocolate Chip Muffin", "Almond Danish", "Blueberry Scone",
    "Cinnamon Roll", "Blueberry Muffin", "Classic Macaron", "Lemon Bars", "Chocolate Eclair",
    "Berry Tart", "Churros", "Brownie", "Tiramisu Cupcake", "Strawberry Shortcake"],
  "Prices": [250, 400, 300, 350, 300, 350, 325, 400, 300, 400, 450, 350, 350, 400, 450],
  "Descriptions": [
    "Flaky and buttery", "Flaky croissant filled with a rich hazelnut chocolate spread",
    "Soft muffin with chocolate chips", "Danish pastry with almond filling",
    "Light scone with fresh blueberries", "Soft roll with cinnamon and sugar, topped with icing",
    "Classic muffin bursting with fresh blueberries", "Delicate French meringue-based cookie with a smooth ganache filling",
    "Tangy lemon filling on a buttery shortbread crust", "Pastry filled with chocolate cream and topped with chocolate glaze",
    "Sweet tart filled with mixed berries and custard", "Cinnamon-sugar coated fried dough sticks",
    "Rich chocolate brownie with a fudgy texture", "Cupcake inspired by classic tiramisu, with coffee and mascarpone frosting",
    "Light shortcake topped with fresh strawberries and whipped cream"]}

dfp = pd.DataFrame(data_p)

for index, row in dfp.iterrows():
    col1, col2, col3 = st.columns([4, 1, 1])
    with col1:
        st.write("----")
        st.subheader(f"{row['Pastries']}:")
        st.write(f"{row['Descriptions']}")
        st.write(f"Price: ₹{row['Prices']}")
    with col2:
        st.write("\n")
        st.write("\n")
        st.write("\n")
        st.write("\n")
        st.write("\n")
        st.write("\n")
        quantityp = st.selectbox("", list(range(0, 31)), key=f"P_{index}")
    with col3:
        st.write("\n")
        st.write("\n")
        st.write("\n")
        st.write("\n")
        st.write("\n")
        st.write("\n")
        st.write("\n")
        st.write("\n")
        if st.button("Add to Cart", key=f"cart_p_{index}"):
            m1.add_to_cart(row['Pastries'], quantityp, row['Prices'], "Pastries")

st.write("---")

# Breakfast Menu Section
st.subheader("Breakfast")
data_b = {"Breakfast": [
    "Avocado Toast", "Pancakes", "Breakfast Burrito", "Breakfast Sandwich", "Classic Oatmeal",
    "Greek Yogurt Parfait", "Fruit Smoothie Bowl", "Berry Yogurt Bowl", "Omelette", "French Toast",
    "Bagel with Cream Cheese", "Belgian Waffles"],
  "Prices": [600, 700, 750, 650, 450, 500, 650, 600, 650, 550, 400, 750],
  "Descriptions": [
    "Toasted bread with mashed avocado and spices", "Fluffy pancakes with maple syrup",
    "Scrambled eggs, cheese, and veggies in a wrap", "Egg, cheese, and your choice of meat on a toasted English muffin",
    "Classic oatmeal served with a choice of toppings such as fresh fruit, nuts, and honey",
    "Greek yogurt with granola and fresh fruit", "Blended fruit topped with granola, nuts, and fresh fruit",
    "Greek yogurt topped with fresh berries, honey, and granola", "Three-egg omelette with your choice of fillings",
    "Bread soaked in egg and milk, grilled and served with syrup", "Freshly baked bagel with a generous layer of cream cheese",
    "Light and crispy waffles served with whipped cream and fresh fruit"]}

dfb = pd.DataFrame(data_b)

for index, row in dfb.iterrows():
    col1, col2, col3 = st.columns([4, 1, 1])
    with col1:
        st.write("----")
        st.subheader(f"{row['Breakfast']}:")
        st.write(f"{row['Descriptions']}")
        st.write(f"Price: ₹{row['Prices']}")
    with col2:
        st.write("\n")
        st.write("\n")
        st.write("\n")
        st.write("\n")
        st.write("\n")
        st.write("\n")
        quantityb = st.selectbox("", list(range(0, 31)), key=f"B_{index}")
    with col3:
        st.write("\n")
        st.write("\n")
        st.write("\n")
        st.write("\n")
        st.write("\n")
        st.write("\n")
        st.write("\n")
        st.write("\n")
        if st.button("Add to Cart", key=f"cart_b_{index}"):
            m1.add_to_cart(row['Breakfast'], quantityb, row['Prices'], "Breakfast")

st.write("---")

# Lunch Menu Section
st.subheader("Lunch")
data_l = {"Lunch": [
    "Club Sandwich", "Caesar Salad", "Veggie Wrap", "Tomato Soup", "Grilled Cheese Sandwich",
    "Falafel Wrap", "Chicken Caesar Wrap", "Fettuccine Alfredo", "Penne Arrabbiata", "Quinoa Salad"],
  "Prices": [800, 700, 600, 500, 550, 600, 750, 900, 850, 650],
  "Descriptions": [
    "Triple-layer sandwich with turkey, bacon, lettuce, and tomato", "Romaine lettuce with Caesar dressing, croutons, and Parmesan cheese",
    "Wrap with roasted veggies, hummus, and greens", "Classic tomato soup", "Melted cheese between two slices of toasted bread",
    "Wrap with falafel, hummus, and greens", "Wrap with grilled chicken, Caesar dressing, lettuce, and Parmesan",
    "Pasta with a rich and creamy Alfredo sauce", "Pasta with a spicy tomato sauce", "Quinoa salad with fresh veggies, herbs, and a light vinaigrette"]}

dfl = pd.DataFrame(data_l)

for index, row in dfl.iterrows():
    col1, col2, col3 = st.columns([4, 1, 1])
    with col1:
        st.write("----")
        st.subheader(f"{row['Lunch']}:")
        st.write(f"{row['Descriptions']}")
        st.write(f"Price: ₹{row['Prices']}")
    with col2:
        st.write("\n")
        st.write("\n")
        st.write("\n")
        st.write("\n")
        st.write("\n")
        st.write("\n")
        quantityl = st.selectbox("", list(range(0, 31)), key=f"L_{index}")
    with col3:
        st.write("\n")
        st.write("\n")
        st.write("\n")
        st.write("\n")
        st.write("\n")
        st.write("\n")
        st.write("\n")
        st.write("\n")
        if st.button("Add to Cart", key=f"cart_l_{index}"):
            m1.add_to_cart(row['Lunch'], quantityl, row['Prices'], "Lunch")

st.write("---")

# Smoothies Menu Section
st.subheader("Smoothies")
data_s = {"Smoothies": [
    "Strawberry Banana", "Green Detox", "Mango Pineapple", "Mixed Berry", "Peanut Butter Banana",
    "Tropical Paradise", "Blueberry Almond", "Acai Superfood", "Chocolate Protein Shake", "Vanilla Chai Smoothie"],
  "Prices": [300, 400, 350, 300, 400, 450, 450, 500, 550, 600],
  "Descriptions": [
    "Fresh strawberries and bananas blended with yogurt", "Green smoothie with spinach, kale, and a hint of apple",
    "Fresh mango and pineapple blended with coconut water", "Mixed berries blended with almond milk",
    "Bananas blended with peanut butter and milk", "Pineapple, mango, and banana blended with coconut water",
    "Fresh blueberries and almonds blended with almond milk", "Acai berries blended with coconut water and banana",
    "Chocolate protein powder blended with milk and banana", "Vanilla chai spices blended with yogurt and milk"]}

dfs = pd.DataFrame(data_s)

for index, row in dfs.iterrows():
    col1, col2, col3 = st.columns([4, 1, 1])
    with col1:
        st.write("----")
        st.subheader(f"{row['Smoothies']}:")
        st.write(f"{row['Descriptions']}")
        st.write(f"Price: ₹{row['Prices']}")
    with col2:
        st.write("\n")
        st.write("\n")
        st.write("\n")
        st.write("\n")
        st.write("\n")
        st.write("\n")
        quantitys = st.selectbox("", list(range(0, 31)), key=f"S_{index}")
    with col3:
        st.write("\n")
        st.write("\n")
        st.write("\n")
        st.write("\n")
        st.write("\n")
        st.write("\n")
        st.write("\n")
        st.write("\n")
        if st.button("Add to Cart", key=f"cart_s_{index}"):
            m1.add_to_cart(row['Smoothies'], quantitys, row['Prices'], "Smoothies")

st.write("---")

# Snacks Menu Section
st.subheader("Snacks")
data_sn = {"Snacks": [
    "Fries", "Onion Rings", "Nachos", "Mozzarella Sticks", "Hummus with Pita",
    "Chicken Wings", "Garlic Bread", "Chips and Salsa", "Stuffed Jalapeños", "Sweet Potato Fries"],
  "Prices": [200, 250, 300, 350, 400, 450, 200, 250, 350, 250],
  "Descriptions": [
    "Crispy golden fries", "Crispy fried onion rings", "Tortilla chips with melted cheese and toppings",
    "Fried mozzarella sticks served with marinara sauce", "Creamy hummus served with warm pita bread",
    "Crispy chicken wings tossed in your choice of sauce", "Garlic bread with a crispy crust and soft center",
    "Crispy tortilla chips served with fresh salsa", "Jalapeños stuffed with cheese and fried to perfection",
    "Crispy sweet potato fries"]}

dfsn = pd.DataFrame(data_sn)

for index, row in dfsn.iterrows():
    col1, col2, col3 = st.columns([4, 1, 1])
    with col1:
        st.write("----")
        st.subheader(f"{row['Snacks']}:")
        st.write(f"{row['Descriptions']}")
        st.write(f"Price: ₹{row['Prices']}")
    with col2:
        st.write("\n")
        st.write("\n")
        st.write("\n")
        st.write("\n")
        st.write("\n")
        st.write("\n")
        quantitysn = st.selectbox("", list(range(0, 31)), key=f"SN_{index}")
    with col3:
        st.write("\n")
        st.write("\n")
        st.write("\n")
        st.write("\n")
        st.write("\n")
        st.write("\n")
        st.write("\n")
        st.write("\n")
        if st.button("Add to Cart", key=f"cart_sn_{index}"):
            m1.add_to_cart(row['Snacks'], quantitysn, row['Prices'], "Snacks")

st.write("---")
