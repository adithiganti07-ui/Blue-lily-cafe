import streamlit as st
import module1 as m1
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
if __name__ == '__main__':
    m1.main()

st.markdown("<h1 style='text-align: center;'>Payment successful!</h1>", unsafe_allow_html=True)
st.markdown("<h2>Order placed,your order will arrive soon</h2>", unsafe_allow_html=True)
st.markdown("<h2>Visit again!!</h2>", unsafe_allow_html=True)

m1.clear_cart()
if st.button("Home"):
    st.switch_page("pages/main_page.py")
