import pandas as pd
from datetime import date

#Store data in CSV files and load them using pandas
assets = pd.read_csv("data/assets.csv")
vulns = pd.read_csv("data/vulnerabilities.csv")
actions = pd.read_csv("data/remediation_actions.csv")


df = vulns.merge(assets, on="asset_id", how="left")

def is_zero_day(row):
    today = date.today()
    vuln_date = pd.to_datetime(row["detected_date"]).date()
    delta = (today - vuln_date).days
    return delta <= 30

def compute_priority_score(row):
    score = row["cvss_score"]

    if row["exposed_to_internet"] == "Yes":
        score += 2
    
    elif row["criticality"] == "High":
        score += 2
    
    elif row["exploit_known"] == "Yes":
        score += 2

    elif row["patch_available"] == "No":
        score += 1

    elif is_zero_day(row):
        score += 3
        
    return score

df["priority_score"] = df.apply(compute_priority_score, axis=1)
print(df[["vuln_id", "asset_id", "cvss_score", "priority_score"]].head())