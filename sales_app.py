import streamlit as st
import pandas as pd

# Title & Subheader
st.title("Sales Summary Dashboard")
st.subheader("Filter sales data by category")

# Hardcoded DataFrame
data = {
    'Product': ['Laptop', 'Shirt', 'Mobile', 'Shoes', 'Watch'],
    'Category': ['Electronics', 'Clothing', 'Electronics', 'Footwear', 'Accessories'],
    'Sales': [50000, 2000, 30000, 4000, 7000]
}
df = pd.DataFrame(data)
# task 1
#selected_category = st.selectbox("choose Category", [""] + list(df['Category'].unique())) # for task 1

# task 2
# Sidebar filter
st.sidebar.header("Filter Options") # for task 2
selected_category = st.sidebar.selectbox("choose Category",[""] + list(df['Category'].unique())) # for task 2

if selected_category != "":
    filtered_df = df[df['Category'] == selected_category]
    #show output
    st.dataframe(filtered_df)

    # Show line chart
    st.line_chart(filtered_df.set_index('Product')['Sales'])
