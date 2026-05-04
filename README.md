Fake Reviews by Bot Detection (Text)

Overview
- End-to-end project to detect likely fake product reviews using TF-IDF + Logistic Regression plus simple behavioral and heuristic features.
- Lightweight and runnable on a modest 8GB PC. Synthetic data generator included.

Files
- data_gen.py       — generate synthetic labeled reviews (data/reviews.csv)
- model.py          — preprocessing, TF-IDF + LogisticRegression training, evaluation, outputs saved to outputs/
- app.py            — Streamlit app to explore flagged reviews (streamlit run app.py)
- requirements.txt  — Python dependencies

Quick start
1. Create a project folder and paste files.
2. Create and activate virtualenv:
   python -m venv .venv
   # macOS/Linux
   source .venv/bin/activate
   # Windows (PowerShell)
   .venv\\Scripts\\Activate.ps1
3. Install dependencies:
   pip install -r requirements.txt
4. Generate synthetic data:
   python data_gen.py
   (Edit N in data_gen.py to reduce size if you need faster runs)
5. Train model and produce outputs:
   python model.py
   Outputs: outputs/model.pkl, outputs/metrics.csv, outputs/flagged_reviews.csv, outputs/roc.png, etc.
6. Explore with Streamlit:
   streamlit run app.py


Business impact
- Flags suspicious reviews (e.g., short repetitive text, new accounts, extreme ratings), enabling trust teams to triage and remove fraudulent content and protect brand reputation and recommendation quality.

