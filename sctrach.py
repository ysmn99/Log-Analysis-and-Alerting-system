from core import auth

# auth.create_user("name", "12345678", "analyst")   # only needed the first time
print(auth.login("name", "12345678") is not None)   # should be True
print(auth.login("name", "wrongpass1") is None)     # should be True
print(auth.login("nobody", "whatever1") is None)    # should be True