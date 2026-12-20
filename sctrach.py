from database.users import get_user_by_name

r = get_user_by_name("yassmin")
print(r["user_name"], r["roles"])