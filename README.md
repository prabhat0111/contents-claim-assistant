# Contents Claim Assistant

A prototype that turns a photo of household items into an editable inventory
for insurance restoration claims.

## Features
- Item detection with Gemini, returned as structured data
- Business rules that flag items for human review
- Blur check before analysis
- Editable table with CSV export
- Evaluation script comparing model output with human corrections

## Tech
Python, Gemini API, Pydantic, Streamlit, pandas, OpenCV

## Run it
```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```
Create a `.env` file containing `GEMINI_API_KEY=your_key`, then run:
```
streamlit run app.py
```

## Limitations
- Suggestions must be reviewed by a person
- Not yet tested on a large set of photos