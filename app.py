import streamlit as st
from src.engine import load, chat, search, analytics
st.set_page_config(page_title="ShopSetu AI",page_icon="🛍️",layout="wide")
st.title("🛍️ ShopSetu AI"); st.caption("One search across neighbourhood stores. Small stores sell together.")
inv=load(); a=analytics(inv)
c=st.columns(4); c[0].metric("Partner stores",a["total_stores"]); c[1].metric("Listings",a["total_listings"])
c[2].metric("Stock-outs rescued by network",a["stockout_listings"]); c[3].metric("Reorder alerts",a["reorder_alerts"])
q=st.text_input("Ask for any product",placeholder="silk saree under 4000 in Banjara Hills")
if q:
    st.success(chat(q,inv))
    for h in search(q,inv): st.write(f"**{h['product']}** — {h['store']}, {h['area']} · Rs {h['price']} · stock {h['stock']} · {h['action']}")
st.subheader("Top sellers (30 days)"); st.table(a["top_sellers"])
