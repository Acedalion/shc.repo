# Deploy to Streamlit

Instructions to deploy this repository to Streamlit Cloud (share.streamlit.io):

- Ensure `requirements.txt` lists dependencies (already provided).
- Push this repo to GitHub.
- On Streamlit Cloud, click **New app**, connect your GitHub repo, select the branch, and set the main file to `streamlit_app.py` (or `learn.py`).

Local run:

```bash
python3 -m pip install -r requirements.txt
streamlit run learn.py
```

If you want Streamlit Cloud to run a specific file, choose `streamlit_app.py` when creating the app.
