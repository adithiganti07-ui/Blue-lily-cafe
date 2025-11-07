import streamlit as st
import module1 as m1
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
if __name__ == '__main__':
    m1.main()
m1.clear_cart()
# Streamlit layout
st.title("Signup Page")     #st.title
username=st.text_input("Username")    #st.text_input
address1=st.text_input("Address1")
address2=st.text_input("Address2")
phoneno=st.text_input("phoneno")
email=st.text_input("Email")
password=st.text_input("Password",type="password")

if st.button("Signup"):     #st.button
    if username and address1 and address2 and phoneno and email and password:
        m1.insert_into_user(username,address1,address2,phoneno,email,password)
    else:
        print("Please fill in all fields")
