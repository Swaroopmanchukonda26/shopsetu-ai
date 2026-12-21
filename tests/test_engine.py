from src.engine import load,search,analytics,chat,referral
inv=load()
def test_search(): assert search("basmati rice",inv)
def test_chat(): assert "Found it" in chat("honey",inv) or "partner" in chat("honey",inv)
def test_analytics(): assert analytics(inv)["total_stores"]==12
def test_referral(): assert referral("silk saree",inv,"Sri Lakshmi Kirana")["referral_commission"]>0
