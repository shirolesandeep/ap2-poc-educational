import time
import uuid

def build_intent_dict(user_id, raw_text):
    return {
        "id": str(uuid.uuid4()),
        "type": "intent_mandate",
        "user_id": user_id,
        "raw_intent": raw_text,
        "timestamp": time.time()
    }

def build_cart_dict(intent):
    return {
        "id": str(uuid.uuid4()),
        "type": "cart_mandate",
        "intent_id": intent["id"],
        "items": [
            {"sku": "demo-001", "title": "Demo Headphones", "price": 49.99}
        ],
        "total": 49.99,
        "timestamp": time.time()
    }

def build_payment_dict(cart):
    return {
        "id": str(uuid.uuid4()),
        "type": "payment_mandate",
        "cart_id": cart["id"],
        "amount": cart["total"],
        "currency": "USD",
        "method": {"type": "card", "last4": "4242"},
        "timestamp": time.time()
    }
