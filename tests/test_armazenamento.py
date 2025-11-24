import pytest
from app.services.upload_service import UploadService
from app.models.file import File
from app.models.user import User
from tests.conftest import usuario_ficticio, usuario_ficticio2

def test_amazenamento_sucesso_retornar_mensagem_ok(usuario_ficticio):
    # Arquivo válido
    file = File(
        nome="relatorio.pdf",
        tipo="pdf",
        tamanho=1024,
        user=usuario_ficticio
    )

    service = UploadService()

    resposta = service.upload_arquivo(usuario_ficticio, file, conexao_estavel=True)

    assert resposta.sucesso is True
    assert resposta.mensagem == "Arquivo anexado com sucesso"

def test_falha_armazenamento_por_instabilidade_internet(usuario_ficticio):
    file = File(
        nome="relatorio.pdf",
        tipo="pdf",
        tamanho=1024,
        user=usuario_ficticio
    )

    service = UploadService()

    resposta = service.upload_arquivo(usuario_ficticio, file, conexao_estavel=False)

    assert resposta.sucesso is False
    assert resposta.mensagem == "Falha no upload. Verifique sua conexão e tente novamente"

def test_tamanho_arquivo_maior_que_permitido(usuario_ficticio):
    file = File(
        nome="relatorio.pdf",
        tipo="pdf",
        tamanho=10241,
        user=usuario_ficticio
    )

    service = UploadService()

    resposta = service.upload_arquivo(usuario_ficticio, file, conexao_estavel=True)

    assert resposta.sucesso is False
    assert resposta.mensagem == "O arquivo excede o tamanho máximo permitido (10240 KB)"

def test_requisicao_1001_deve_ir_para_fila(usuario_ficticio):
    file = File(
        nome="relatorio.pdf",
        tipo="pdf",
        tamanho=1024,
        user=usuario_ficticio
    )

    service = UploadService()
    service.requisicoes_ativas = service.CAPACIDADE_MAXIMA
    quant_fila = len(service.fila)

    resposta = service.upload_arquivo(usuario_ficticio, file, conexao_estavel=True)

    assert resposta.sucesso is True
    assert resposta.mensagem == "O seu arquivo será armazenado em poucos minutos"
    assert len(service.fila) == quant_fila + 1

def test_usuario_nao_autorizado_visualizar_arquivos(usuario_ficticio, usuario_ficticio2):
    file = File(
        nome="relatorio.pdf",
        tipo="pdf",
        tamanho=1024,
        user=usuario_ficticio2
    )

    service = UploadService()

    resposta = service.upload_arquivo(usuario_ficticio, file, conexao_estavel=True)

    assert resposta.sucesso is False
    assert resposta.mensagem == "Usuário sem autorização para acessar esses aquivos."