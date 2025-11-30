import jwt
from jwcrypto import jwk

def load_private_pem(path):
    with open(path, "rb") as f:
        return f.read()

def load_public_pem(path):
    with open(path, "rb") as f:
        return f.read()

def load_jwk(path):
    with open(path, "r") as f:
        return jwk.JWK.from_json(f.read())

def sign_jws(priv_pem, payload: dict, kid=None):
    headers = {"alg": "ES256"}
    if kid:
        headers["kid"] = kid
    return jwt.encode(payload, priv_pem, algorithm="ES256", headers=headers)

def verify_jws(jws_token, pub_pem):
    return jwt.decode(jws_token, pub_pem, algorithms=["ES256"])
