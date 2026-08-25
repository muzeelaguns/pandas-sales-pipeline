import pandas as pd
sales_df = pd.read_csv("sales.csv")
products_df = pd.read_csv("products.csv")
targets_df = pd.read_csv("targets.csv")

sales_shape = sales_df.shape
products_shape = products_df.shape
targets_shape = targets_df.shape
sales_missing = sales_df.isnull().sum()
products_missing = products_df.isnull().sum().sum()
targets_missing = targets_df.isnull().sum().sum()
summary = {
    "sales_shape": sales_shape,
    "products_shape": products_shape,
    "targets_shape": targets_shape,
    "sales_missing": sales_missing,
    "products_missing": products_missing,
    "targets_missing": targets_missing
}
print(summary)
sales_product = pd.merge(sales_df, products_df, on = "product_id", how = "left")
sales_product_target = pd.merge(sales_product, targets_df, on = "salesperson", how = "left")
sales_product_target_shape = sales_product_target.shape
print(f"Shape of merged DataFrame: {sales_product_target_shape}")
print(sales_product_target.head())
sales_product_target["revenue"] = sales_product_target["quantity"] * sales_product_target["price"]
sales_product_target["month"] = pd.to_datetime(sales_product_target["date"]).dt.month
sales_person_summmary = sales_product_target.groupby("salesperson").agg(
    total_revenue = ("revenue", "sum")
)
category_summary = sales_product_target.groupby("category").agg(
    
    total_revenue = ("revenue", "sum")
)
product_summary = sales_product_target.groupby("product_name").agg(
    total_quantity = ("quantity", "sum")
)
best_product = product_summary["total_quantity"].idxmax()

day_summary = sales_product_target.groupby("date").agg(
    total_revenue = ("revenue", "sum")
)
best_selling_day = day_summary["total_revenue"].idxmax()

perf = sales_product_target.groupby("salesperson").agg(
    revenue = ("revenue", "sum"),
    target = ("monthly_target", "first")
).reset_index()
perf["achievement"] = ((perf["revenue"]/ perf["target"]) *100).round(1)
perf["status"] = perf["achievement"].apply(lambda x: "On track" if x >=80 else "Behind" )

sales_product_target.to_csv("sales_summary.csv", index=False)
perf.to_csv("performance_report.csv", index=False)
print("\n===== PERFORMANCE REPORT =====")
print(perf.to_string(index=False))
print(f"\nBest-selling product : {best_product}")
print(f"Highest revenue day  : {best_selling_day}")
print("\nFiles saved: sales_summary.csv, performance_report.csv")