import pandas as pd
import streamlit as st
from storage import save, new_run_id

from pipeline import process_photo

st.title("Contents Claim Assistant")

loss_type = st.selectbox("Type of loss", ["unknown", "water", "smoke", "fire", "other"])
file = st.file_uploader("Upload a photo", type=["jpg", "jpeg", "png"])

if file:
    st.image(file)

    if st.button("Analyze"):
        with st.spinner("Analyzing..."):
            st.session_state.results = process_photo(file, loss_type)
            st.session_state.file_id = file.file_id
            st.session_state.run_id = new_run_id()
            save(st.session_state.run_id, "model", st.session_state.results)

    if st.session_state.get("file_id") == file.file_id:
        table = st.data_editor(pd.DataFrame(st.session_state.results), num_rows="dynamic")
        st.download_button("Download CSV", table.to_csv(index=False), "inventory.csv")
        if st.button("Save corrections"):
            save(st.session_state.run_id, "corrected", table.to_dict("records"))
            st.success("Saved")