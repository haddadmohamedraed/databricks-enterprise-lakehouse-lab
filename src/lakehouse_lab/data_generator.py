from __future__ import annotations
import json, random
from datetime import datetime, timedelta, timezone

COUNTRIES = ["FR", "DE", "IT", "GB", "ES"]
CHANNELS = ["WEB", "MOBILE", "STORE"]
PRODUCTS = [
    (1, "Classic Bag", "BAGS", 5200.0),
    (2, "Silk Scarf", "ACCESSORIES", 620.0),
    (3, "Eau de Parfum", "FRAGRANCE", 180.0),
    (4, "Jacket", "READY_TO_WEAR", 6800.0),
    (5, "Watch", "WATCHES", 9100.0),
]

def generate_customers(n=200, seed=42):
    r = random.Random(seed)
    rows=[]
    for i in range(1,n+1):
        country=r.choice(COUNTRIES)
        rows.append({"customer_id":i,"email":f"customer{i}@example.com","country":country,"segment":r.choice(["NEW","LOYAL","VIP"])})
    return rows

def generate_orders(n=1200, seed=43):
    r=random.Random(seed); now=datetime.now(timezone.utc); rows=[]
    for i in range(1,n+1):
        p=r.choice(PRODUCTS); qty=r.randint(1,3); gross=round(p[3]*qty,2); disc=round(gross*r.choice([0,0,0.05,0.10]),2)
        rows.append({
            "order_id":i,"customer_id":r.randint(1,200),"product_id":p[0],"quantity":qty,
            "gross_amount":gross,"discount_amount":disc,"status":r.choice(["PAID","SHIPPED","SHIPPED","CANCELLED"]),
            "channel":r.choice(CHANNELS),"order_ts":(now-timedelta(days=r.randint(0,400),minutes=r.randint(0,1440))).isoformat()
        })
    # intentional duplicate to demonstrate deduplication
    rows.append(dict(rows[10]))
    return rows

def generate_events(start_id=1, n=500, seed=44):
    r=random.Random(seed+start_id); now=datetime.now(timezone.utc); rows=[]
    for i in range(start_id,start_id+n):
        rows.append({"event_id":i,"customer_id":r.randint(1,200),"event_type":r.choice(["PAGE_VIEW","ADD_TO_CART","CHECKOUT"]),"event_ts":(now-timedelta(minutes=r.randint(0,120))).isoformat()})
    return rows
