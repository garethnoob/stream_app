import streamlit as st
import pandas as pd 


def main():
    st.title("Hello from stream-app!")
    st.write("This is a simple Streamlit app.")
    df = pd.DataFrame({
        'Column 1': [1, 2, 3],
        'Column 2': ['A', 'B', 'C']
    })
    st.write(df)

    city_list = ['New York', 'Los Angeles', 'Chicago']
    st.subheader("User Input")
    user_input = st.text_input("Enter some text:")
    selected_city = st.selectbox("Select a city:", options=city_list)
    st.write("You entered:", user_input)
    st.write("You selected:", selected_city)


if __name__ == "__main__":
    main()
