from app.models.enum_tipo_pessoa import TipoPessoa
from app.models.endereco import Endereco

class User:
    def __init__(
        self,
        id,
        nome,
        email,
        telefone,
        senha,
        endereco: Endereco,
        tipo_pessoa: TipoPessoa
    ):
        self.id = id
        self.nome = nome
        self.email = email
        self.telefone = telefone
        self.senha = senha
        self.endereco = endereco
        self.tipo_pessoa = tipo_pessoa
