import streamlit as st
import module1 as m1
import mysql.connector as mc
import pandas as pd
mycon=mc.connect(user="adithi",host="localhost",passwd="adithi123",database="cafe")
cur=mycon.cursor()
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
# Display Cart from Database
st.markdown("<h1 style='text-align: center;'>Cart</h1>", unsafe_allow_html=True)

# Fetch cart items from the database
cur.execute("SELECT item_name, price, quantity FROM Cart")
cart_items = cur.fetchall()

if cart_items:
    # Convert the cart items into a Pandas DataFrame for better presentation
    cart_df = pd.DataFrame(cart_items, columns=["Item", "Price", "Quantity"])
    
    # Add a column to calculate the total price for each row
    cart_df['Total Price'] = cart_df['Price'] * cart_df['Quantity']
    
    # Display the cart in a table format
    st.table(cart_df)  # You can also use st.dataframe(cart_df) if you want interactivity
    
    # Calculate and display the overall total price
    total_price = cart_df['Total Price'].sum()
    st.write(f"**Total Price: ₹{total_price}**")
else:
    st.write("Your cart is empty.")

col1,col2,col3=st.columns([2,2,2])
with col1:
    if st.button("MENU"):
        st.switch_page("pages/menu_page.py")
     
if st.button("Pay"):
    st.switch_page("pages/paymentpage.py")
    
        
        
