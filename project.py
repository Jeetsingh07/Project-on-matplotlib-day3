import pandas as pd
import matplotlib.pyplot as plt

# ✅ Load Excel file (adjust the path if needed)
df = pd.read_excel(
    r"C:\Users\jeetk\OneDrive\Desktop\Pandas\SampleSuperstore.xlsx",
    sheet_name='Orders'
)

# ✅ Drop missing values
df = df.dropna(subset=['Order Date', 'Ship Date', 'Sales', 'Profit', 'Quantity', 'Discount', 'Category', 'Sub-Category', 'Region', 'Segment', 'State', 'City', 'Country', 'Postal Code', 'Customer Name', 'Customer ID', 'Product Name', 'Product ID', 'Order ID'])


# ✅ Count orders per category
type_count = df['Category'].value_counts()

# ✅ Plot
plt.figure(figsize=(10,6))
type_count.plot(kind='bar', color=['skyblue', 'salmon', 'lightgreen'])
plt.title('Number of Orders by Category')
plt.xlabel('Category')
plt.ylabel('Number of Orders')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
