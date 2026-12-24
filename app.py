import pandas as pd
import streamlit as st

from pipeline import process_photo
from storage import save, new_run_id

st.set_page_config(page_title="Contents Claim Assistant", layout="wide")

ACTIONS = ["clean", "repair", "replace", "inspect", "no_action"]

with st.sidebar:
    st.header("New inventory")
    loss_type = st.selectbox("Type of loss", ["unknown", "water", "smoke", "fire", "other"])
    files = st.file_uploader(
        "Photos", type=["jpg", "jpeg", "png"], accept_multiple_files=True
    )
    analyze_clicked = st.button(
        "Analyze photos", type="primary", disabled=not files, width="stretch"
    )

st.title("Contents Claim Assistant")

if not files:
    st.info("Add photos in the sidebar to start an inventory.")
    st.stop()

batch = [f.file_id for f in files]

with st.expander("Photos", expanded=st.session_state.get("batch") != batch):
    st.image(files, width=180, caption=[f.name for f in files])

if analyze_clicked:
    results = []
    progress = st.progress(0, text="Analyzing photos")
    for index, file in enumerate(files, start=1):
        try:
            items = process_photo(file, loss_type)
        except Exception as error:
            st.error(f"{file.name}: {error}")
        else:
            for item in items:
                item["id"] = len(results) + 1
                item["photo"] = file.name
                results.append(item)
        progress.progress(index / len(files), text=f"{index} of {len(files)} done")
    progress.empty()

    if results:
        st.session_state.results = results
        st.session_state.batch = batch
        st.session_state.run_id = new_run_id()
        save(st.session_state.run_id, "model", results)

if st.session_state.get("batch") != batch:
    st.stop()

summary = st.container()

table = st.data_editor(
    pd.DataFrame(st.session_state.results),
    key=st.session_state.run_id,
    num_rows="dynamic",
    hide_index=True,
    width="stretch",
    column_order=[
        "needs_review", "name", "quantity", "suggested_action", "visible_damage",
        "damage_cause", "category", "visibility", "reason", "photo",
    ],
    column_config={
        "needs_review": st.column_config.CheckboxColumn("Check"),
        "name": "Item",
        "quantity": st.column_config.NumberColumn("Qty", min_value=1, step=1),
        "suggested_action": st.column_config.SelectboxColumn("Action", options=ACTIONS),
        "visible_damage": st.column_config.TextColumn("Damage", width="large"),
        "damage_cause": st.column_config.SelectboxColumn(
            "Cause", options=["wear", "loss_related", "unclear", "none"]
        ),
        "category": st.column_config.SelectboxColumn(
            "Category",
            options=["electronics", "textile", "furniture", "document", "other"],
        ),
        "visibility": st.column_config.SelectboxColumn("View", options=["full", "partial"]),
        "reason": st.column_config.TextColumn("Reason", width="large"),
        "photo": "Photo",
    },
)

with summary:
    total, check, replace = st.columns(3)
    total.metric("Items listed", len(table))
    check.metric("To check", int(table["needs_review"].eq(True).sum()))
    replace.metric("To replace", int(table["suggested_action"].eq("replace").sum()))

save_col, download_col = st.columns(2)
if save_col.button("Save corrections", width="stretch"):
    save(st.session_state.run_id, "corrected", table.to_dict("records"))
    st.toast("Corrections saved")
download_col.download_button(
    "Download CSV",
    table.drop(columns="id").to_csv(index=False),
    "inventory.csv",
    width="stretch",
)