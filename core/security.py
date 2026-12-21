import hashlib, secrets, hmac

def hash_password(password, salt):
    password_en = password.encode()
    salt_en = salt.encode()
    password_hash = hashlib.pbkdf2_hmac("sha256", password_en, salt_en, 100_000)    #if the salts accidantly are genrated the same the func regenrates up until 100,000 times

    return password_hash.hex()

def create_password_record(password):       #salt lets users have the same password but be saved with different passwords in database
    saltN = secrets.token_hex()
    password_hash = hash_password(password, saltN)

    return password_hash, saltN

def verify_password(password, stored_hash, stored_salt):
    a = hash_password(password, stored_salt)
    b = stored_hash
    return hmac.compare_digest(a,b)


    
