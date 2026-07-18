import streamlit as st
import pandas as pd 


def main():
    st.title("Hello from stream-app!")
    st.write("This is a simple Streamlit app.")
    file = st.file_uploader('add file here', ['.xlsx', 'xlsm'], False)

    if file:
        st.write('you have added a file')
    df = pd.DataFrame({
        'Column 1': [1, 2, 3],
        'Column 2': ['A', 'B', 'C']
    })
    st.dataframe(df, hide_index=True)

    city_list = ['New York', 'Los Angeles', 'Chicago']
    st.subheader("User Input")
    user_input = st.text_input("Enter some text:")
    selected_city = st.selectbox("Select a city:", options=city_list)
    st.write("You entered:", user_input)
    st.write("You selected:", selected_city)

    service = 98


    st.html("""
<style>
    [data-testid="stMetric"] {
        text-align: center;
    }

    [data-testid="stMetricDelta"] {
        justify-content: center;
    }
</style>
""")


    col1, col2 = st.columns(2)

    with col1:
        st.metric('OTIF',f'{service}%', -45,'inverse',border=True)
    with col2:
        st.metric('OTIF',f'{service}%', -45,'inverse',border=True,)
        
if __name__ == "__main__":
    main()
