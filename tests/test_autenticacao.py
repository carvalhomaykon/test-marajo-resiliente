import pytest
from app.models.endereco import Endereco
from app.models.user import User
from app.models.enum_tipo_pessoa import TipoPessoa
from app.services.user_service import UserService

def test_cadastro_realizado_sucesso():
    service = UserService()

    endereco1 = Endereco(cep="66000-000", rua="Rua das Palmeiras", numero="123", complemento="Casa 2", bairro="Centro", estado="PA", municipio="Belém")

    novo_user = User(
        id=1,
        nome="Maria da Silva",
        email="maria@teste.com",
        telefone="(91) 99999-0000",
        senha="123",
        endereco=endereco1,
        tipo_pessoa=TipoPessoa.COMUNIDADE_TRADICIONAL
    )

    resposta = service.adicionar(novo_user, conexao_estavel=True)

    assert resposta.sucesso == True
    assert resposta.mensagem == "Usuário cadastrado com sucesso."

def test_cadastro_com_entrada_invalida_email():
    service = UserService()

    endereco1 = Endereco(cep="66000-000", rua="Rua das Palmeiras", numero="123", complemento="Casa 2", bairro="Centro", estado="PA", municipio="Belém")

    novo_user = User(
        id=1,
        nome="Maria da Silva",
        email="@teste.com",
        telefone="(91) 99999-0000",
        senha="123",
        endereco=endereco1,
        tipo_pessoa=TipoPessoa.COMUNIDADE_TRADICIONAL
    )

    resposta = service.adicionar(novo_user, conexao_estavel=True)

    assert resposta.sucesso == False
    assert resposta.mensagem == "E-mail inválido. Insira um e-mail válido."

def test_cadastro_com_entrada_invalida_telefone():
    service = UserService()

    endereco1 = Endereco(cep="66000-000", rua="Rua das Palmeiras", numero="123", complemento="Casa 2", bairro="Centro", estado="PA", municipio="Belém")

    novo_user = User(
        id=1,
        nome="Maria da Silva",
        email="maria@teste.com",
        telefone="(91) 99999-00000",
        senha="123",
        endereco=endereco1,
        tipo_pessoa=TipoPessoa.COMUNIDADE_TRADICIONAL
    )

    resposta = service.adicionar(novo_user, conexao_estavel=True)

    assert resposta.sucesso == False
    assert resposta.mensagem == "Telefone inválido. Use o formato (91) 99999-9999."

def test_cadastro_com_entrada_invalida_cep():
    service = UserService()

    endereco1 = Endereco(cep="66000-0001", rua="Rua das Palmeiras", numero="123", complemento="Casa 2", bairro="Centro", estado="PA", municipio="Belém")

    novo_user = User(
        id=1,
        nome="Maria da Silva",
        email="maria@teste.com",
        telefone="(91) 99999-0000",
        senha="123",
        endereco=endereco1,
        tipo_pessoa=TipoPessoa.COMUNIDADE_TRADICIONAL
    )

    resposta = service.adicionar(novo_user, conexao_estavel=True)

    assert resposta.sucesso == False
    assert resposta.mensagem == "CEP inválido. Use o formato 66000-000."

def test_email_ou_telefone_cadastrados():
    service = UserService()

    endereco1 = Endereco(cep="66000-000", rua="Rua das Palmeiras", numero="123", complemento="Casa 2", bairro="Centro", estado="PA", municipio="Belém")

    user1 = User(
        id=1,
        nome="Maria da Silva",
        email="maria@teste.com",
        telefone="(91) 99999-0000",
        senha="123",
        endereco=endereco1,
        tipo_pessoa=TipoPessoa.COMUNIDADE_TRADICIONAL
    )

    user2 = User(
        id=1,
        nome="Joao da Silva",
        email="maria@teste.com",
        telefone="(91) 99999-0000",
        senha="123",
        endereco=endereco1,
        tipo_pessoa=TipoPessoa.PESCADOR
    )

    service.adicionar(user1, conexao_estavel=True)
    resposta = service.adicionar(user2, conexao_estavel=True)

    assert resposta.sucesso == False
    assert resposta.mensagem == "Email ou telefone já cadastrados."

def cadastro_nao_realizado_instabilidade_internet():
    service = UserService()

    endereco1 = Endereco(cep="66000-000", rua="Rua das Palmeiras", numero="123", complemento="Casa 2", bairro="Centro", estado="PA", municipio="Belém")

    novo_user = User(
        id=1,
        nome="Maria da Silva",
        email="maria@teste.com",
        telefone="(91) 99999-0000",
        senha="123",
        endereco=endereco1,
        tipo_pessoa=TipoPessoa.COMUNIDADE_TRADICIONAL
    )

    resposta = service.adicionar(novo_user, conexao_estavel=False)

    assert resposta.sucesso == False
    assert resposta.mensagem == "Falha na autenticacao. Verifique sua conexão e tente novamente."