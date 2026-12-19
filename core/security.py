import hashlib, secrets, hmac

def hash_password(password, salt):
    password_en = password.encode()
    salt_en = salt.encode()
    password_hash = hashlib.pbkdf2_hmac("sha256", password_en, salt_en, 100_000)

    return password_hash.hex()

def create_password_record(password):
    saltN = secrets.token_hex()
    password_hash = hash_password(password, saltN)

    return password_hash, saltN

def verify_password(password, stored_hash, stored_salt):
    a = hash_password(password, stored_salt)
    b = stored_hash
    return hmac.compare_digest(a,b)


    
