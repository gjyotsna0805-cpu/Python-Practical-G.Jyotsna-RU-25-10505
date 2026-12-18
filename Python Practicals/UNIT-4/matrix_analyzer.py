
# NumPy Numerical Weather/Sales Matrix Analyzer
# Array Creation, Indexing, Slicing, Reshaping and Broadcasting

import numpy as np

# Step 1: Create a 1D NumPy array of 120 random values

np.random.seed(42)

sales = np.random.randint(100, 1000, size=120)

print("========== ORIGINAL 1D ARRAY ==========")
print(sales)

# Step 2: Reshape into a 30-day x 4-store matrix

sales_matrix = sales.reshape(30, 4)

print("\n========== 30-DAY SALES MATRIX ==========")
print(sales_matrix)

# Step 3: Create a weekly view (3 weeks x 10 days x 4 stores)

weekly_view = sales_matrix.reshape(3, 10, 4)

print("\n========== WEEKLY VIEW ==========")
print(weekly_view)

# Step 4: Row-wise statistics (daily statistics)

print("\n========== ROW-WISE STATISTICS ==========")

daily_sum = np.sum(sales_matrix, axis=1)
daily_mean = np.mean(sales_matrix, axis=1)
daily_std = np.std(sales_matrix, axis=1)
daily_max_store = np.argmax(sales_matrix, axis=1)

print("Daily Sales Sum:")
print(daily_sum)

print("\nDaily Average Sales:")
print(np.round(daily_mean, 2))

print("\nDaily Standard Deviation:")
print(np.round(daily_std, 2))

print("\nStore with Maximum Sales Each Day (0-3):")
print(daily_max_store)

# Step 5: Column-wise statistics (store statistics)

print("\n========== COLUMN-WISE STATISTICS ==========")

store_sum = np.sum(sales_matrix, axis=0)
store_mean = np.mean(sales_matrix, axis=0)
store_std = np.std(sales_matrix, axis=0)
store_max_day = np.argmax(sales_matrix, axis=0)

print("Total Sales per Store:")
print(store_sum)

print("\nAverage Sales per Store:")
print(np.round(store_mean, 2))

print("\nStandard Deviation per Store:")
print(np.round(store_std, 2))

print("\nDay with Maximum Sales for Each Store (0-29):")
print(store_max_day)

# Step 6: Extract specific week and store slices

print("\n========== INDEXING AND SLICING ==========")

# First week (days 1-10)
first_week = weekly_view[0]
print("First Week Sales:")
print(first_week)

# Second week, first store
second_week_first_store = weekly_view[1, :, 0]
print("\nSecond Week - Store 1:")
print(second_week_first_store)

# First 5 days, all stores
first_five_days = sales_matrix[0:5, :]
print("\nFirst 5 Days Sales:")
print(first_five_days)

# All days, third store
third_store = sales_matrix[:, 2]
print("\nSales of Store 3:")
print(third_store)

# Step 7: Boolean indexing - identify outliers above 90th percentile

print("\n========== OUTLIER DETECTION ==========")

percentile_90 = np.percentile(sales_matrix, 90)

outliers = sales_matrix[sales_matrix > percentile_90]

print("90th Percentile:", percentile_90)
print("Outlier Values:")
print(outliers)

# Step 8: Broadcasting - calculate percentage share

print("\n========== BROADCASTING ==========")

# Calculate each store's percentage contribution to daily sales
daily_totals = sales_matrix.sum(axis=1, keepdims=True)

percentage_share = (sales_matrix / daily_totals) * 100

print("Daily Percentage Share of Each Store:")
print(np.round(percentage_share, 2))

# Apply 5% tax to all sales values
tax_rate = 0.05

sales_with_tax = sales_matrix * (1 + tax_rate)

print("\nSales After 5% Tax:")
print(np.round(sales_with_tax, 2))

# Step 9: Replace invalid values with masked medians

print("\n========== INVALID VALUE HANDLING ==========")

# Make a copy of the original matrix
sales_data = sales_matrix.astype(float).copy()

# Insert some invalid values for demonstration
sales_data[2, 1] = np.nan
sales_data[5, 2] = np.nan
sales_data[10, 3] = np.nan

print("Matrix with Invalid Values:")
print(sales_data)

# Create a masked array to ignore NaN values
masked_sales = np.ma.masked_invalid(sales_data)

# Calculate median of each store, ignoring invalid values
store_medians = np.ma.median(masked_sales, axis=0)

print("\nMedian of Each Store:")
print(store_medians)

# Replace invalid values with corresponding store median
rows, columns = np.where(np.isnan(sales_data))

sales_data[rows, columns] = store_medians[columns]

print("\nCleaned Sales Matrix:")
print(sales_data)

# Step 10: Final summary

print("\n========== FINAL SUMMARY ==========")

print("Total Days:", sales_matrix.shape[0])
print("Number of Stores:", sales_matrix.shape[1])
print("Total Sales:", np.sum(sales_matrix))
print("Overall Average Sales:", round(np.mean(sales_matrix), 2))
print("Highest Sales:", np.max(sales_matrix))
print("Lowest Sales:", np.min(sales_matrix))

print("\nNumPy Matrix Analysis Completed Successfully!")
