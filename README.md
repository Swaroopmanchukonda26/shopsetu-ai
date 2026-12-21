# ShopSetu AI — Neighbourhood Store Network with RAG Search & Retail Analytics

**Setu = bridge.** ShopSetu connects cloth stores, grocery/kirana stores, small-mid shops and malls into one searchable network, so a customer can find any product across nearby stores, reserve/buy it, and stores help each other instead of losing the sale.

By **Swaroop Manchukonda** — Data Analyst | SQL, Excel, Power BI, Python, GenAI/RAG

## The problem (why this is new)
Small stores have no digital catalogue. A customer asks for a silk saree or organic honey, the shop says "not available", and the sale is lost — even though a partner store 2 km away has it in stock. Malls and big apps win because they are searchable. ShopSetu makes every small store searchable, together.

## How it works
1. **Digitise** — each store's products, price, stock, area and rating become one shared catalogue (96 listings, 12 stores in the demo data).
2. **Ask in plain language** — "silk saree near Banjara Hills", "basmati rice in Kukatpally". RAG-style retrieval ranks results by match, stock, rating, price and area.
3. **Buy / reserve** — in-stock items can be reserved for pickup or ordered.
4. **Stores help each other** — if Store A is out of stock, it refers the customer to partner Store B and earns a **5% referral commission**. No lost sales.
5. **Analytics for owners** — top sellers, stock-outs, reorder alerts, expiry-risk items, dead-stock value, category revenue.

## Run
```bash
pip install -r requirements.txt
streamlit run app.py
python -m src.engine
pytest -q
```

## Tech stack
Python, retrieval/RAG ranking, retail analytics, Streamlit. Roadmap: LlamaIndex + Groq LLM chat over live catalogues, WhatsApp ordering for kirana stores, barcode/photo product onboarding, UPI payments, delivery partner integration.

## Resume bullets
- Built ShopSetu AI, a neighbourhood store-network platform connecting grocery, clothing and supermarket stores into one RAG-searchable catalogue with inter-store referral commission logic and retail analytics (stock-outs, reorder/expiry alerts, category revenue).
- Designed natural-language product retrieval ranking by relevance, live stock, rating, price and locality across 12 stores / 96 listings, with an aesthetic live demo and Streamlit app.

GitHub: https://github.com/Swaroopmanchukonda26 · LinkedIn: https://www.linkedin.com/in/swaroop-manchukonda
