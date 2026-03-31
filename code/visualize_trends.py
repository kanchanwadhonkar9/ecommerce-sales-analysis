import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def load_data():
    return pd.read_csv('../data/sales_data.csv')

def visualize_trends(df):
    df['order_date'] = pd.to_datetime(df['order_date'])
    df['month'] = df['order_date'].dt.strftime('%b')
    
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    
    category_sales = df.groupby('category')['total_price'].sum().sort_values(ascending=False)
    axes[0, 0].pie(category_sales, labels=category_sales.index, autopct='%1.1f%%', startangle=90)
    axes[0, 0].set_title('Sales by Category')
    
    monthly_revenue = df.groupby('month')['total_price'].sum().reindex(['Jan','Feb','Mar','Apr','May','Jun'])
    axes[0, 1].bar(monthly_revenue.index, monthly_revenue.values, color='steelblue')
    axes[0, 1].set_xlabel('Month')
    axes[0, 1].set_ylabel('Revenue ($)')
    axes[0, 1].set_title('Monthly Revenue Trend')
    
    top_products = df.groupby('product_name')['total_price'].sum().sort_values(ascending=True).tail(5)
    axes[1, 0].barh(top_products.index, top_products.values, color='coral')
    axes[1, 0].set_xlabel('Revenue ($)')
    axes[1, 0].set_title('Top 5 Products by Revenue')
    
    region_sales = df.groupby('region')['total_price'].sum()
    axes[1, 1].bar(region_sales.index, region_sales.values, color='green')
    axes[1, 1].set_xlabel('Region')
    axes[1, 1].set_ylabel('Revenue ($)')
    axes[1, 1].set_title('Revenue by Region')
    
    plt.tight_layout()
    plt.savefig('../reports/sales_trends.png', dpi=150)
    print("Visualization saved to reports/sales_trends.png")

if __name__ == "__main__":
    df = load_data()
    visualize_trends(df)
