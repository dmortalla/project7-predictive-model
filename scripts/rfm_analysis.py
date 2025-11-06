import os, pandas as pd, sqlalchemy
from datetime import datetime

POSTGRES_URL = os.getenv("POSTGRES_URL")

df = pd.read_csv("data/transactions.csv", parse_dates=["order_date"])
ref_date = datetime(2025, 7, 1)

rfm = (
    df.groupby("customer_id")
    .agg({
        "order_date": lambda x: (ref_date - x.max()).days,
        "order_id": "count",
        "amount": "sum"
    })
    .rename(columns={"order_date": "Recency", "order_id": "Frequency", "amount": "Monetary"})
    .reset_index()
)

rfm["R_Score"] = pd.qcut(rfm["Recency"], 5, labels=[5,4,3,2,1]).astype(int)
rfm["F_Score"] = pd.qcut(rfm["Frequency"].rank(method="first"), 5, labels=[1,2,3,4,5]).astype(int)
rfm["M_Score"] = pd.qcut(rfm["Monetary"].rank(method="first"), 5, labels=[1,2,3,4,5]).astype(int)
rfm["RFM_Segment"] = rfm["R_Score"].astype(str) + rfm["F_Score"].astype(str) + rfm["M_Score"].astype(str)
rfm["RFM_Score"] = rfm[["R_Score","F_Score","M_Score"]].sum(axis=1)

def segment(x):
    if x >= 13: return "Champion"
    elif x >= 10: return "Loyal"
    elif x >= 7: return "At Risk"
    else: return "Hibernating"

rfm["Segment"] = rfm["RFM_Score"].apply(segment)

engine = sqlalchemy.create_engine(POSTGRES_URL)
rfm.to_sql("customer_rfm", con=engine, if_exists="replace", index=False)
print("✅ RFM segmentation data uploaded to PostgreSQL.")
