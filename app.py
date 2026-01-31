import streamlit as st
import pandas as pd

st.header("First app")
st.title("Demo")
st.subheader("Enter your name")

name = st.text_input("Enter your name")
if name:
    st.write(f"aagaya : {name}")
else:
    st.write(f"Hello user")

print("Task 1 completed")

st.write("`Harsh` *needs* **Job** _ASAP_" ,123)

st.markdown("### Code Markdown")

st.code('''
def get_name(name):
    print(f"Hello {name}")


''',language="python")

st.markdown("### latex Markdown $a^2 +b^2 = c^2$")
st.success("Yay Streamlit is working")
st.warning("Warning")
st.error("Error")
st.info("Info")
st.markdown("> **Tip**")

if st.button("Click me"):
    st.write("Clicked")

chioce = st.radio("Select an option",[1,2,3,4])
st.write(f"selected: {chioce}")

confirm = st.checkbox("Agree")
disagree = st.checkbox("Dissagree")
if confirm:
    st.write("Agreed")
elif disagree:
    st.write("Disagrred")
elif confirm and disagree:
    st.write("Please select one")

game  =st.selectbox(f"select your fave game: ",["pubg","valorant","Delta force","GTA V"])
st.write(f"selected game: {game}")


games  =st.multiselect(f"select your fave game: ",["pubg","valorant","Delta force","GTA V"])
st.write(f"selected game: {games}")

age = st.slider("age", 0,100,25)
st.write(age)

num = st.number_input("age")
st.write(int(num))

bio = st.text_area("bio")
st.write("you bio", bio)

upload_file = st.file_uploader("Upload data file", type=['.csv',".xlsx"])

if upload_file is not None:
    file_name = upload_file.name
    if file_name.endswith(".csv"):
        content = pd.read_csv(upload_file)
        st.write(content)

    elif file_name.endswith(".xlsx"):
        content = pd.read_excel(upload_file)
        st.write(content)
    else:
        st.write("file formate wrong")

print(type(upload_file))