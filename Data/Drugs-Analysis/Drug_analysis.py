import requests
import pandas as pd

url = "https://raw.githubusercontent.com/MainakRepositor/Datasets/refs/heads/master/drug200.csv"

res = requests.get(url)

with open("drug_data.csv", "wb") as file:
    file.write(res.content)

df = pd.read_csv("drug_data.csv")
print(df.head())