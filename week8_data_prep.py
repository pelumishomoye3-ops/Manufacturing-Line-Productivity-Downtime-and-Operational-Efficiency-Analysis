import pandas as pd

# Keep this script in the same folder as the workbook
file = "Manufacturing_Line_Productivity.xlsx"

batches = pd.read_excel(file, sheet_name="Line productivity")
products = pd.read_excel(file, sheet_name="Products")
factors = pd.read_excel(file, sheet_name="Downtime factors")
wide = pd.read_excel(file, sheet_name="Line downtime", header=1)  # row 1 is a title row

# Data quality checks
for name, table in [("batches", batches), ("products", products),
                    ("factors", factors), ("downtime", wide)]:
    print(name, table.shape, "duplicates:", table.duplicated().sum())
    print(table.isna().sum()[lambda s: s > 0])
print("Duplicate batch IDs:", batches["Batch"].duplicated().sum())
print("Unknown products:", (~batches["Product"].isin(products["Product"])).sum())

# Actual duration in minutes (% 1440 handles batches that cross midnight)
def minutes(t):
    return t.hour * 60 + t.minute

batches["ActualMin"] = [(minutes(e) - minutes(s)) % 1440
                        for s, e in zip(batches["Start Time"], batches["End Time"])]
batches = batches.merge(products[["Product", "Min batch time"]], on="Product", how="left")
batches["ExcessMin"] = batches["ActualMin"] - batches["Min batch time"]

# Wide to long: one row per batch and factor. Blank = no downtime recorded (assumption)
downtime = wide.melt(id_vars="Batch", var_name="Factor", value_name="Minutes").dropna()
downtime["Factor"] = downtime["Factor"].astype(int)

# Compare recorded downtime with excess time
recorded = downtime.groupby("Batch")["Minutes"].sum()
gap = batches["ExcessMin"] - batches["Batch"].map(recorded).fillna(0)
print("Batches where downtime and excess differ:", (gap != 0).sum())

batches["LongDelay"] = (batches["ActualMin"] >= 1.5 * batches["Min batch time"]).map({True: "Yes", False: "No"})
print("Batches taking 1.5x minimum or more:", (batches["LongDelay"] == "Yes").sum())
print("Efficiency %:", round(batches["Min batch time"].sum() / batches["ActualMin"].sum() * 100, 1))

batches.to_csv("fact_batches.csv", index=False)
downtime.to_csv("fact_downtime.csv", index=False)
products.to_csv("dim_products.csv", index=False)
factors.to_csv("dim_factors.csv", index=False)
