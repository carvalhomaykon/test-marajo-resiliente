from app.models.user import User

class File:
    def __init__(self, nome, tipo, tamanho, user:User):
        self.nome = nome
        self.tipo = tipo
        self.tamanho = tamanho
        self.user = user
