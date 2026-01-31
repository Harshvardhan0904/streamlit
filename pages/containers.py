import streamlit as st

with st.container():
    st.write("This is container")

col1,col2 = st.columns(2)
with col1:
    st.write("Col1 content")
with col2:
    st.write("Col2 content")

with st.expander("More info"):
    button = st.button("cheating")
    if button:
        st.write("Hackef")

# options = st.sidebar.selectbox("Pages",["Home","About","links"])

# st.sidebar.write("Sidebar contents")
# st.write(f"Current page: {options}")