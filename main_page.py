import streamlit as st
from PIL import Image
import pandas as pd
import module1 as m1
import sys
import mysql.connector as mc
import base64
import os
st.set_page_config(page_title="Blue Lily Cafe", page_icon="☕", layout="wide")

# Set background image path
image_path = "D:\\Python312\\pages\\cafe1mainpage.jpeg"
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
mycon=mc.connect(user="adithi",host="localhost",passwd="adithi123",database="cafe")
cur=mycon.cursor()

if __name__ == '__main__':
    m1.main()
st.markdown("<h1>About us</h1>", unsafe_allow_html=True)
st.subheader("Blue Lily Cafe is a cozy and elegant coffee house located in the heart of the city.")
st.subheader("We offer a wide variety of coffee blends, delicious pastries, and a relaxing atmosphere for you to unwind.")
st.subheader("Whether you're here for a quick coffee break or to enjoy a leisurely afternoon, Blue Lily Cafe is the perfect spot.")
col1,col2,col3=st.columns([2,2,2])
with col1:
    st.write("To order delicious coffees and pastries!!")
    if st.button("MENU"):
        st.switch_page("pages/menu_page.py")
with col2:
    st.write("Make sure you login for a better experience!")
    if st.button("LOGIN"):
         st.switch_page("login_page.py")
with col3:
    st.write("Make sure you sign in for amazing deals!")
    if st.button("SIGNIN"):
        st.switch_page("D:\Python312\pages\sign up.py")

    

# Services section
st.write("---")
st.header("Our Services")
st.write("""
- Free Wi-Fi
- Cozy Seating Area
- Outdoor Seating
- Takeaway and Delivery
""")

# Contact information
st.write("---")
st.header("Contact Us")
st.write("📍 Location: 123 Coffee Street, Cityville")
st.write("📞 Phone: (123) 456-7890")
st.write("📧 Email: contact@bluelilycafe.com")

# Footer with social media links
st.write("---")
st.write("Follow us on social media for the latest updates!")
st.write("[Instagram](https://instagram.com) | [Facebook](https://facebook.com) | [Twitter](https://twitter.com)")
