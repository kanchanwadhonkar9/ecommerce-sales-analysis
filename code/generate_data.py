import pandas as pd

SALES_DATA = """order_id,customer_id,product_name,category,quantity,unit_price,order_date,region
ORD001,CUST001,Laptop Pro,Electronics,2,999.99,2026-01-15,North
ORD002,CUST002,Running Shoes,Clothing,1,89.99,2026-01-16,South
ORD003,CUST003,Garden Tools Set,Home & Garden,1,149.99,2026-01-17,East
ORD004,CUST004,Smartphone X,Electronics,1,699.99,2026-01-18,West
ORD005,CUST005,Winter Jacket,Clothing,1,199.99,2026-01-19,North
ORD006,CUST006,LED Desk Lamp,Home & Garden,2,45.99,2026-01-20,South
ORD007,CUST007,Wireless Mouse,Electronics,3,29.99,2026-01-21,East
ORD008,CUST008,Denim Jeans,Clothing,2,59.99,2026-01-22,West
ORD009,CUST009,Plant Pot Set,Home & Garden,4,24.99,2026-01-23,North
ORD010,CUST010,Tablet Mini,Electronics,1,449.99,2026-01-24,South
ORD011,CUST011,Summer Dress,Clothing,2,79.99,2026-01-25,East
ORD012,CUST012,Bicycle Helmet,Sports,1,34.99,2026-01-26,West
ORD013,CUST013,Gaming Console,Electronics,1,399.99,2026-01-27,North
ORD014,CUST014,Cotton T-Shirt,Clothing,5,19.99,2026-01-28,South
ORD015,CUST015,Bookshelf,Home & Garden,1,129.99,2026-01-29,East
ORD016,CUST001,Laptop Pro,Electronics,1,999.99,2026-02-10,North
ORD017,CUST002,Formal Shirt,Clothing,3,49.99,2026-02-11,South
ORD018,CUST003,Cooking Utensils,Home & Garden,1,89.99,2026-02-12,East
ORD019,CUST004,Smart Watch,Electronics,1,299.99,2026-02-13,West
ORD020,CUST005,Wool Sweater,Clothing,2,89.99,2026-02-14,North
ORD021,CUST006,Garden Hose,Home & Garden,1,39.99,2026-02-15,South
ORD022,CUST007,Keyboard Mechanical,Electronics,1,129.99,2026-02-16,East
ORD023,CUST008,Track Pants,Clothing,2,39.99,2026-02-17,West
ORD024,CUST009,Throw Pillows,Home & Garden,3,29.99,2026-02-18,North
ORD025,CUST010,Headphones,Electronics,2,149.99,2026-02-19,South
ORD026,CUST011,Blazer,Clothing,1,149.99,2026-02-20,East
ORD027,CUST012,Yoga Mat,Sports,1,24.99,2026-02-21,West
ORD028,CUST013,Monitor 27inch,Electronics,1,349.99,2026-02-22,North
ORD029,CUST014,Polo Shirt,Clothing,4,29.99,2026-02-23,South
ORD030,CUST015,Storage Cabinet,Home & Garden,1,179.99,2026-02-24,East
ORD031,CUST001,Wireless Earbuds,Electronics,2,79.99,2026-03-05,North
ORD032,CUST002,Leather Belt,Clothing,1,34.99,2026-03-06,South
ORD033,CUST003,Tools Set,Home & Garden,1,199.99,2026-03-07,East
ORD034,CUST004,Tablet Pro,Electronics,1,899.99,2026-03-08,West
ORD035,CUST005,Hoodie,Clothing,2,59.99,2026-03-09,North
ORD036,CUST006,Plant Stand,Home & Garden,2,49.99,2026-03-10,South
ORD037,CUST007,Webcam HD,Electronics,1,89.99,2026-03-11,East
ORD038,CUST008,Sneakers,Clothing,1,119.99,2026-03-12,West
ORD039,CUST009,Garden Furniture,Home & Garden,1,299.99,2026-03-13,North
ORD040,CUST010,Smart Speaker,Electronics,3,49.99,2026-03-14,South
ORD041,CUST011,Cardigan,Clothing,2,69.99,2026-03-15,East
ORD042,CUST012,Dumbbells Set,Sports,1,79.99,2026-03-16,West
ORD043,CUST013,Router WiFi,Electronics,1,129.99,2026-03-17,North
ORD044,CUST014,Scarf,Clothing,2,24.99,2026-03-18,South
ORD045,CUST015,Mirror Decor,Home & Garden,1,89.99,2026-03-19,East
ORD046,CUST001,Gaming Mouse,Electronics,1,69.99,2026-04-02,North
ORD047,CUST002,Shorts,Clothing,3,29.99,2026-04-03,South
ORD048,CUST003,Water Fountain,Home & Garden,1,149.99,2026-04-04,East
ORD049,CUST004,Smartphone Y,Electronics,1,799.99,2026-04-05,West
ORD050,CUST005,Cap,Clothing,2,19.99,2026-04-06,North
"""

def generate_sales_data():
    lines = SALES_DATA.strip().split('\n')
    import csv
    from io import StringIO
    
    data = list(csv.DictReader(StringIO(SALES_DATA)))
    df = pd.DataFrame(data)
    df['quantity'] = pd.to_numeric(df['quantity'])
    df['unit_price'] = pd.to_numeric(df['unit_price'])
    df['total_price'] = df['quantity'] * df['unit_price']
    df['order_date'] = pd.to_datetime(df['order_date'])
    df['month'] = df['order_date'].dt.strftime('%b')
    df['year'] = df['order_date'].dt.year
    
    for _ in range(400):
        import random
        idx = random.randint(0, len(data) - 1)
        row = data[idx].copy()
        row['order_id'] = f"ORD{random.randint(1000,9999)}"
        row['quantity'] = random.randint(1, 5)
        row['total_price'] = row['quantity'] * float(row['unit_price'])
        days_offset = random.randint(0, 120)
        row['order_date'] = pd.Timestamp('2026-01-01') + pd.Timedelta(days=days_offset)
        row['month'] = row['order_date'].strftime('%b')
        data.append(row)
    
    df = pd.DataFrame(data)
    df.to_csv('sales_data.csv', index=False)
    print(f"Generated {len(df)} sales records")

if __name__ == "__main__":
    import os
    os.makedirs('data', exist_ok=True)
    generate_sales_data()
