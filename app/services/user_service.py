from app.models.user import User
import re

class RespostaAutenticacao:
    def __init__(self, sucesso, mensagem):
        self.sucesso = sucesso
        self.mensagem = mensagem

class UserService:
    def __init__(self):
        self.usuarios = []

    def adicionar(self, user: User, conexao_estavel):

        resposta_entradas = self.verificar_entradas_invalidas(user)
        if resposta_entradas.sucesso is False:
            return resposta_entradas

        resposta_verificacao = self.verificar_email_telefone_cadastrados(user)
        if resposta_verificacao.sucesso is False:
            return resposta_verificacao
        
        reposta_verificacao_conexao = self.verificar_conexao(conexao_estavel)
        if reposta_verificacao_conexao is False:
            return reposta_verificacao_conexao

        self.usuarios.append(user)

        return RespostaAutenticacao(
            sucesso=True,
            mensagem="Usuário cadastrado com sucesso."
        )

    def listar(self):
        return self.usuarios

    def verificar_entradas_invalidas(self, user):
        telefone_formatado = re.sub(r"\D", "", user.telefone)
        if len(telefone_formatado) != 11:
            return RespostaAutenticacao(
                sucesso=False,
                mensagem="Telefone inválido. Use o formato (91) 99999-9999."
            )
        user.telefone = telefone_formatado

        cep_formatado = re.sub(r"\D", "", user.endereco.cep)
        if len(cep_formatado) != 8:
            return RespostaAutenticacao(
                sucesso=False,
                mensagem="CEP inválido. Use o formato 66000-000."
            )
        user.endereco.cep = cep_formatado

        padrao_email = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
        if not re.match(padrao_email, user.email):
            return RespostaAutenticacao(
                sucesso=False,
                mensagem="E-mail inválido. Insira um e-mail válido."
            )

        return RespostaAutenticacao(
            sucesso=True,
            mensagem="Entradas formatadas e validadas."
        )

    def verificar_email_telefone_cadastrados(self, user):
        for user_cadastrado in self.usuarios:
            if user_cadastrado.email == user.email or user_cadastrado.telefone == user.telefone:
                return RespostaAutenticacao(
                    sucesso=False,
                    mensagem="Email ou telefone já cadastrados."
                )

        return RespostaAutenticacao(
            sucesso=True,
            mensagem="Dados não cadastrados previamente."
        )
    
    def verificar_conexao(self, conexao_estavel):
        if not conexao_estavel:
            return RespostaAutenticacao(
                sucesso=False,
                mensagem="Falha na autenticacao. Verifique sua conexão e tente novamente."
            )
        
        return RespostaAutenticacao(
            sucesso=True, 
            mensagem="Conexão estável"
        )