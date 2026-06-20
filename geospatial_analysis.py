import pandas as pd

df = pd.read_csv("data/sales_data.csv")

high_demand = df[
    (df["Sales"] > 8000)
    &
    (df["Customers"] > 250)
]

print(high_demand)