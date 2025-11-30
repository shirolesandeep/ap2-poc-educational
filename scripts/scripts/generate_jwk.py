from jwcrypto import jwk

key = jwk.JWK.generate(kty="EC", crv="P-256")

priv_jwk = key.export(private_key=True)
pub_jwk = key.export(private_key=False)

with open("user_jwk.json", "w") as f:
    f.write(priv_jwk)

with open("user_jwk_pub.json", "w") as f:
    f.write(pub_jwk)

pem_priv = key.export_to_pem(private_key=True, password=None)
pem_pub = key.export_to_pem()

with open("user_priv.pem", "wb") as f:
    f.write(pem_priv)

with open("user_pub.pem", "wb") as f:
    f.write(pem_pub)

print("Generated JWK + PEM keys.")
