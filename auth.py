import json
import os
from user import User

JSON_FILE="users.json"
JSON_FILE = os.path.join(os.path.dirname(__file__), "users.json")
users=[]
def load_users():
    with open(JSON_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)
        return [User(**u) for u in data]

def save_users(users):
    with open(JSON_FILE, "w", encoding="utf-8") as f:
        json.dump([u.to_dict() for u in users], f, indent=4)
def register_user(name,email,role,age,password):
    users=load_users()
    # Aynı email ile kayıt varsa uyar
    for u in users:
        if u.email==email:
          return f"bu e posta zaten kayıtlı: {email}"
        
    if len(password)<8:
          return f"şifre 8 karakter küçük olamaz"
    new_user=User(name,email,role,age,password)
    users.append(new_user)
    return f"kullanıcı kaydedildi"
   
def login_user(email,password):
    users=load_users()
    for u in users:
       if u.email==email and u.password==password:
          return f"hoşgeldin ,{u.name}"

    return f"e posta bulunamadı kayıt olun"