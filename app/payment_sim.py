def process_payment(payment_mandate):
    if payment_mandate["amount"] <= 1000:
        return {"status": "success", "tx_id": "tx123"}
    return {"status": "failure", "reason": "amount exceeded sandbox limit"}