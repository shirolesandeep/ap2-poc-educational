from app.jws_utils import load_private_pem, load_public_pem, sign_jws, verify_jws
from app.agent import build_intent_dict, build_cart_dict, build_payment_dict
from app.payment_sim import process_payment

import json

PRIV = "user_priv.pem"
PUB = "user_pub.pem"

def main():
    priv = load_private_pem(PRIV)
    pub = load_public_pem(PUB)

    print("Enter intent (e.g. 'buy headphones under 50 USD')")
    txt = input("> ").strip()
    user_id = "demo_user"

    # INTENT MANDATE
    intent = build_intent_dict(user_id, txt)
    intent_jws = sign_jws(priv, intent, kid="demo-key-1")
    print("\nIntent JWS:\n", intent_jws)
    print("Verified payload:", verify_jws(intent_jws, pub))

    # CART MANDATE
    cart = build_cart_dict(intent)
    cart_jws = sign_jws(priv, cart, kid="demo-key-1")
    print("\nCart JWS:\n", cart_jws)
    print("Verified payload:", verify_jws(cart_jws, pub))

    # PAYMENT MANDATE
    pay = build_payment_dict(cart)
    pay_jws = sign_jws(priv, pay, kid="demo-key-1")
    print("\nPayment JWS:\n", pay_jws)
    print("Verified payload:", verify_jws(pay_jws, pub))

    # SIMULATE PAYMENT
    resp = process_payment(pay)
    print("\nPayment Response:", resp)

if __name__ == "__main__":
    main()
