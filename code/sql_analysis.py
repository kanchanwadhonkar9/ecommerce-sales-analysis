import pandas as pd
import sqlite3

def create_database():
    conn = sqlite3.connect(':memory:')
    df = pd.read_csv('../data/sales_data.csv')
    df.to_sql('sales', conn, index=False, if_exists='replace')
    return conn

def top_selling_categories(conn):
    query = """
    SELECT category, SUM(quantity) as total_qty, SUM(total_price) as revenue
    FROM sales
    GROUP BY category
    ORDER BY revenue DESC
    """
    result = pd.read_sql_query(query, conn)
    print("\n=== TOP SELLING CATEGORIES ===")
    print(result.to_string(index=False))
    return result

def peak_revenue_months(conn):
    query = """
    SELECT month, SUM(total_price) as revenue
    FROM sales
    GROUP BY month
    ORDER BY revenue DESC
    """
    result = pd.read_sql_query(query, conn)
    print("\n=== PEAK REVENUE MONTHS ===")
    print(result.to_string(index=False))
    return result

def top_products(conn):
    query = """
    SELECT product_name, category, SUM(quantity) as total_qty, SUM(total_price) as revenue
    FROM sales
    GROUP BY product_name
    ORDER BY revenue DESC
    LIMIT 10
    """
    result = pd.read_sql_query(query, conn)
    print("\n=== TOP 10 PRODUCTS ===")
    print(result.to_string(index=False))
    return result

def region_analysis(conn):
    query = """
    SELECT region, COUNT(*) as orders, SUM(total_price) as revenue
    FROM sales
    GROUP BY region
    ORDER BY revenue DESC
    """
    result = pd.read_sql_query(query, conn)
    print("\n=== REGION-WISE SALES ===")
    print(result.to_string(index=False))
    return result

if __name__ == "__main__":
    conn = create_database()
    top_selling_categories(conn)
    peak_revenue_months(conn)
    top_products(conn)
    region_analysis(conn)
    conn.close()
