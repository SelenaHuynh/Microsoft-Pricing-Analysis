import pandas as pd
import numpy as np

np.random.seed(42)

dates = pd.date_range(start="2025-01-01", end="2025-12-31", freq="D")

stores = [
    ("S001", "Sydney CBD"),
    ("S002", "North Sydney"),
    ("S003", "Parramatta"),
    ("S004", "Chatswood"),
    ("S005", "Bondi Junction"),
]

products = [
    ("Surface", "Surface Laptop 7", 2199),
    ("Surface", "Surface Pro 11", 2199),
    ("Xbox", "Xbox Series X", 799),
    ("Xbox", "Xbox Series S", 499),
    ("Accessories", "Surface Pen", 299),
    ("Accessories", "Xbox Controller", 89),
]

rows = []

for date in dates:
    for store_id, location in stores:
        for category, product, price in products:
            
            # Base demand
            base_units = {
                "Surface": np.random.randint(0, 3),
                "Xbox": np.random.randint(0, 5),
                "Accessories": np.random.randint(1, 8)
            }[category]

            # Seasonal boost
            if date.month in [6, 11, 12]:  # EOFY + Black Friday + Xmas
                base_units += np.random.randint(0, 3)

            demo_count = np.random.randint(0, 6)
            units_sold = max(0, base_units + int(demo_count * 0.3))

            revenue = units_sold * price

            rows.append([
                date,
                store_id,
                location,
                category,
                product,
                price,
                units_sold,
                demo_count,
                revenue
            ])

df = pd.DataFrame(rows, columns=[
    "date", "store_id", "store_location",
    "product_category", "product_name",
    "price", "units_sold", "demo_count", "revenue"
])

df.to_csv("retail_sales_2025.csv", index=False)

