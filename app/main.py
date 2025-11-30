from fastapi import FastAPI
from app.jws_utils import sign_jws, verify_jws, load_private_pem, load_public_pem
from app.agent import build_intent_dict, build_cart_dict, build_payment_dict
from app.payment_sim import process_payment

app = FastAPI(title="AP2 PoC API")

priv = load_private_pem("user_priv.pem")
pub = load_public_pem("user_pub.pem")

@app.post("/intent")
def api_intent(raw_text: str, user_id: str = "demo_user"):
    intent = build_intent_dict(user_id, raw_text)
    jws = sign_jws(priv, intent, kid="demo-key-1")
    return {"jws": jws, "payload": verify_jws(jws, pub)}

@app.post("/cart")
def api_cart(intent_id: str, raw_text: str = ""):
    intent = {"id": intent_id, "raw_intent": raw_text}
    cart = build_cart_dict(intent)
    jws = sign_jws(priv, cart, kid="demo-key-1")
    return {"jws": jws, "payload": verify_jws(jws, pub)}

@app.post("/pay")
def api_pay(cart_id: str, amount: float = 49.99):
    cart = {"id": cart_id, "total": amount}
    pay = build_payment_dict(cart)
    jws = sign_jws(priv, pay, kid="demo-key-1")
    resp = process_payment(pay)
    return {"jws": jws, "payload": verify_jws(jws, pub), "payment_response": resp}
