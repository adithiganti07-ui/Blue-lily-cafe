import streamlit as st
import mysql.connector as mc
#Function to insert data into the MySQL database
#Signuppage
def insert_into_user(username,address1,address2,phoneno,email, password):
    connection=mc.connect(user="adithi",host="localhost",passwd="adithi123",database="cafe")
    if connection.is_connected():
            cursor=connection.cursor()
            query="insert into member(username,address1,address2,phoneno,email,password) values (%s,  %s,%s,%s,%s,%s)"
            values=(username,address1,address2,phoneno, email,password)
            cursor.execute(query, values)
            connection.commit()
            st.switch_page("pages/main_page.py")
            
            if connection.is_connected():
                cursor.close()
                connection.close()
#Function to add logo to the webpage
#most pages
from PIL import Image
def load_logo():
    logo = Image.open('C:\\Users\\sivag\\Downloads\\bluelily_logo.jpeg')
    return logo
def create_layout():
    st.title('')  
    st.markdown("<h1 style='text-align: center;'>Welcome to Blue Lily cafe!</h1>", unsafe_allow_html=True)
from PIL import Image, ImageDraw
def display_logo(logo):
    mask = Image.new('L', logo.size, 0)
    draw = ImageDraw.Draw(mask) 
    draw.ellipse((0, 0) + logo.size, fill=255)
    
    logo.putalpha(mask)
    
  
    col1, col2, col3 = st.columns([4, 1,4])
    with col2:
        st.image(logo, output_format="PNG", width=200)
def main():
    logo = load_logo()
    create_layout()
    display_logo(logo)
#Cart page
def add_to_cart(item, quantity, price, category):
    mycon = mc.connect(user="adithi", host="localhost", passwd="adithi123", database="cafe")
    cur = mycon.cursor()

    # Check if the item already exists in the cart
    check_query = "SELECT quantity FROM cart WHERE item_name = %s"
    cur.execute(check_query, (item,))
    result = cur.fetchone()

    if result:  # If the item exists, update the quantity
        new_quantity =quantity  # Adding the selected quantity to the existing one
        if new_quantity > 0:
            update_query = "UPDATE cart SET quantity = %s WHERE item_name = %s"
            cur.execute(update_query, (new_quantity, item))
            st.success(f"Updated {item} to {new_quantity} in the cart.")
        else:
            st.warning("Quantity must be greater than zero.")
    else:  # If the item doesn't exist, insert it as new
        if quantity > 0:
            insert_query = "INSERT INTO cart (item_name, quantity, price, category) VALUES (%s, %s, %s, %s)"
            cur.execute(insert_query, (item, quantity, price, category))
            st.success(f"Added {quantity} x {item} to the cart.")
        else:
            st.warning("Please select a valid quantity.")

    mycon.commit()  # Commit changes to the database
    cur.close()
    mycon.close()

def get_cart_items():
    mycon = mc.connect(user="adithi", host="localhost", passwd="adithi123", database="cafe")
    cur = mycon.cursor()
    cur.execute("SELECT item_name, quantity, price, category FROM cart")
    return cur.fetchall()

# Function to calculate the total price
def calculate_total(cart_items):
    mycon = mc.connect(user="adithi", host="localhost", passwd="adithi123", database="cafe")
    cur = mycon.cursor()
    total = sum(item[1] * item[2] for item in cart_items)
    return total

# Function to clear the cart after checkout
def clear_cart():
    mycon = mc.connect(user="adithi", host="localhost", passwd="adithi123", database="cafe")
    cur = mycon.cursor()
    cur.execute("DELETE FROM cart")
    mycon.commit()
#Background image for all pages
def load_image(image_path):
    # Check if the file exists
    import base64
    import os
    if os.path.exists(image_path):
        with open(image_path, "rb") as image_file:
            return base64.b64encode(image_file.read()).decode()
    else:
        st.error("Image not found.")
        return None
