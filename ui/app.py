import streamlit as st
import requests

st.title("Resume Screening")

upload_file = st.file_uploader(
    "Upload a resume(*file should be in pdf):", type='pdf')

if upload_file is not None:
    st.write("File uploaded successfully", upload_file.name)

    if st.button('process resume'):
        response = requests.post(
            "http://127.0.0.1:8000/screening/",
            files={'resume': upload_file}
        )

        if response.status_code == 200:
            response_data = response.json()
            st.success("Resume processed successfully!")
            st.json(response_data)          # ✅ displays full JSON
        else:
            # ✅ shows what went wrong
            st.error(f"Error {response.status_code}: {response.text}")
