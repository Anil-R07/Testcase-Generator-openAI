import streamlit as st
import requests

st.title("AI Test Case Generator")

option = st.radio("Choose input type:", ["Paste User Story", "Linear Issue URL"])

# -------------------------------
# OPTION 1: Paste User Story
# -------------------------------
if option == "Paste User Story":
    user_story = st.text_area("Enter User Story")

    if st.button("Generate"):
        res = requests.post(
            "http://localhost:8000/generate-from-text",
            params={"user_story": user_story}
        )

        data = res.json()

        if "preview" in data:
            st.text(data["preview"])
            st.success(f"CSV Generated: {data['file']}")
        else:
            st.error("Something went wrong")
            st.write(data)


# -------------------------------
# OPTION 2: Linear URL
# -------------------------------
else:
    issue_url = st.text_input("Enter Linear Issue URL")

    if st.button("Generate"):
        res = requests.get(
            "http://localhost:8000/generate-from-linear",
            params={"issue_url": issue_url}
        )

        data = res.json()

        if "preview" in data:
            st.text(data["preview"])
            st.success(f"CSV Generated: {data['file']}")
        else:
            st.error("Something went wrong")
            st.write(data)