import streamlit as st
import mysql.connector as mc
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
mycon=mc.connect(user="adithi",host="localhost",passwd="adithi123",database="cafe")
cur=mycon.cursor()
m1.clear_cart()

a=cur.execute("select username from member")
b=cur.fetchall()
c=cur.execute("select password from member")
d=cur.fetchall()

st.title("Login")
login_form = st.form("login_form")
username_input = login_form.text_input("Username")
password_input = login_form.text_input("Password", type="password")
login_button = login_form.form_submit_button("Login")
if login_button:
    for i in range(cur.rowcount):#[0,1]
            if username_input==b[i][0] and password_input==d[i][0]:
                st.switch_page("pages/main_page.py")

                break
    else:
        st.error("Invalid username or password")    
if (st.button("signup")):
    st.switch_page("pages/sign up.py")
