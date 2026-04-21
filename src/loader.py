import pandas as pd

#Store data in CSV files and load them using pandas
assets = pd.read_csv("data/assets.csv")
vulns = pd.read_csv("data/vulnerabilities.csv")
actions = pd.read_csv("data/remediation_actions.csv")

print("Assets:")
print(assets.head(), "\n")

print("Vulnerabilities:")
print(vulns.head(), "\n")

print("Remediation actions:")
print(actions.head())