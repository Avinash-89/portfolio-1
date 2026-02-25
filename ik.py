import pandas as pd

# =============================
# 1. Load the supermarket dataset
# =============================

# Example: Replace with your actual file path
df = pd.read_csv("supermarket_sales.csv")

print("🔹 Original Data:")
print(df.head(), "\n")

# =============================
# 2. Remove rows with missing values
# =============================

# Drops rows that contain any NaN (null) values
df.dropna(inplace=True)

# =============================
# 3. Fix column data types
# =============================

# Example conversions — adjust column names as per your dataset
# Convert 'Quantity' and 'Unit price' to numeric
df['Quantity'] = df['Quantity'].astype(int)
df['Unit price'] = df['Unit price'].astype(float)

# Convert 'Total' to float (if needed)
df['Total'] = df['Total'].astype(float)

# =============================
# 4. Format date columns
# =============================

# Convert 'Date' column to datetime format
df['Date'] = pd.to_datetime(df['Date'], errors='coerce')

# Remove any rows where date conversion failed (invalid date)
df.dropna(subset=['Date'], inplace=True)

# =============================
# 5. Optional: Add new calculated columns
# =============================

# Example: Extract month and day from date
df['Month'] = df['Date'].dt.month_name()
df['Day'] = df['Date'].dt.day_name()

# =============================
# 6. Save cleaned data
# =============================

df.to_csv("cleaned_supermarket_sales.csv", index=False)

print("✅ Data cleaned and saved as 'cleaned_supermarket_sales.csv'!")

# =============================
# 7. Display summary
# =============================

print("\n🔹 Cleaned Data Info:")
print(df.info())
print("\n🔹 Cleaned Data Preview:")
print(df.head())
