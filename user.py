class User:
    def __init__(self,name,email,role,age,password):
        self.name=name
        self.email=email
        self.role=role
        self.age=age
        self.password=password

    def to_dict(self):
        """Nesneyi JSON için dict’e çevirir"""
        return {
            "name": self.name,
            "email": self.email,
            "role": self.role,
            "age": self.age,
            "password": self.password
        }
    def __repr__(self):
        return f"<User {self.name}, {self.role}>"









