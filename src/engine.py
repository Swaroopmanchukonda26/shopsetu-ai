"""ShopSetu AI engine: natural-language product search across a network of
small/mid stores, inter-store referral when out of stock, and retail analytics."""
import json, re
from collections import defaultdict
def load(path="data/inventory.json"): return json.load(open(path))
SYN={"rice":["basmati","rice"],"oil":["oil"],"honey":["honey"],"kurta":["kurta"],"saree":["saree"],
 "shoes":["shoes","footwear"],"earbuds":["earbuds","headphones"],"coffee":["coffee"],"dal":["dal","lentil"],
 "hoodie":["hoodie","winter"],"bedsheet":["bedsheet"],"yoga":["yoga"],"mixer":["mixer","grinder"]}
def search(query,inv,area=None,limit=5):
    q=query.lower(); words=set(re.findall(r"[a-z]+",q))
    for k,v in SYN.items():
        if k in words: words.update(v)
    hits=[]
    for item in inv:
        text=(item["product"]+" "+item["category"]).lower()
        score=sum(1 for w in words if w in text)
        if score:
            rank=score*10 + (5 if item["stock"]>0 else 0) + item["rating"] - item["price"]/2000
            if area and area.lower() in item["area"].lower(): rank+=4
            hits.append({**item,"rank":round(rank,2),
              "action":"Buy here" if item["stock"]>0 else "Refer to partner store"})
    return sorted(hits,key=lambda x:-x["rank"])[:limit]
def referral(query,inv,from_store):
    """Store A does not stock it -> earn referral commission from partner store B."""
    hits=[h for h in search(query,inv,limit=10) if h["stock"]>0 and h["store"]!=from_store]
    if not hits: return None
    best=hits[0]; return {**best,"referral_commission":round(best["price"]*0.05),
      "message":f"{from_store} refers customer to {best['store']} ({best['area']}) and earns 5% commission."}
def analytics(inv):
    by_cat=defaultdict(lambda:{"revenue":0,"units":0,"stockouts":0,"dead_stock_value":0})
    for i in inv:
        c=by_cat[i["category"]]; c["revenue"]+=i["price"]*i["sold_30d"]; c["units"]+=i["sold_30d"]
        if i["stock"]==0: c["stockouts"]+=1
        if i["sold_30d"]<15 and i["stock"]>20: c["dead_stock_value"]+=i["price"]*i["stock"]
    top=sorted(inv,key=lambda x:-x["sold_30d"])[:5]
    reorder=[i for i in inv if i["stock"]<=5 and i["sold_30d"]>=60]
    expiry=[i for i in inv if i["expiry_days"]<=45 and i["stock"]>10]
    return {"by_category":dict(by_cat),"top_sellers":[{"product":t["product"],"store":t["store"],"sold_30d":t["sold_30d"]} for t in top],
      "reorder_alerts":len(reorder),"expiry_risk_items":len(expiry),
      "total_stores":len({i["store"] for i in inv}),"total_listings":len(inv),
      "stockout_listings":sum(1 for i in inv if i["stock"]==0)}
def chat(query,inv):
    area=next((i["area"] for i in inv if i["area"].lower() in query.lower()),None)
    hits=search(query,inv,area=area)
    if not hits: return "I could not find that in any partner store yet. Try rice, kurta, saree, earbuds or honey."
    h=hits[0]
    if h["stock"]>0:
        return f"Found it: {h['product']} at {h['store']}, {h['area']} for Rs {h['price']} ({h['stock']} in stock, rated {h['rating']}). You can reserve and pick up, or order for delivery."
    return f"That is out of stock nearby, but a partner store can fulfil it: {h['product']} at {h['store']}, {h['area']} for Rs {h['price']}."
if __name__=="__main__":
    inv=load(); print(chat("I need basmati rice near Kukatpally",inv)); print(analytics(inv))
