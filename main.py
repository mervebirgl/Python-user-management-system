from auth import register_user, login_user

print(register_user("merve","mervebirgul","ogrenci",21,"mervebirgll"))
print(register_user("ayse","aysegmail","student",23,"ayse4545"))

print(login_user("mervebirgul","mervebirgll"))
print(login_user("aysegmail","ayse4545"))
