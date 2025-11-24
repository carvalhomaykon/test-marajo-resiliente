import pytest

from app.models.user import User
from app.models.endereco import Endereco
from app.models.enum_tipo_pessoa import TipoPessoa
from app.services.user_service import UserService


@pytest.fixture
def endereco_ficticio():
    return Endereco(
        cep="66000-000",
        rua="Rua das Palmeiras",
        numero="123",
        complemento="Casa 2",
        bairro="Centro",
        estado="PA",
        municipio="Belém"
    )


@pytest.fixture
def usuario_ficticio(endereco_ficticio):
    return User(
        id=1,
        nome="Maria Silva",
        email="maria.silva@gmail.com",
        telefone="91999999999",
        senha="senha123",
        endereco=endereco_ficticio,
        tipo_pessoa=TipoPessoa.AGRICULTOR
    )

@pytest.fixture
def usuario_ficticio2(endereco_ficticio):
    return User(
        id=2,
        nome="Marcos Silva",
        email="marcos.silva@gmail.com",
        telefone="91999999995",
        senha="senha123",
        endereco=endereco_ficticio,
        tipo_pessoa=TipoPessoa.PESCADOR
    )


# -------------- CADASTRANDO USUÁRIOS FICTICIOS --------------
@pytest.fixture
def repo_populado():
    service = UserService()

    endereco1 = Endereco("66010-001", "Av. Presidente Vargas", 100, "Centro", "Belém", "PA")
    endereco2 = Endereco("69005-040", "Rua da Instalação", 45, "Japim", "Manaus", "AM")

    usuarios = [
        User(
            id=1,
            nome="Maria da Silva",
            email="maria@teste.com",
            telefone="(91) 99999-0000",
            senha="123",
            endereco=endereco1,
            tipo_pessoa=TipoPessoa.QUILOMBOLA
        ),
        User(
            id=2,
            nome="João Souza",
            email="joao@teste.com",
            telefone="(91) 98888-0000",
            senha="abc",
            endereco=endereco2,
            tipo_pessoa=TipoPessoa.COMUNIDADE_TRADICIONAL
        )
    ]

    for usuario in usuarios:
        service.adicionar(usuario)

    return service
