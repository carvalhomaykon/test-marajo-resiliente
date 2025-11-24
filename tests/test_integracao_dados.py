import pytest
from app.services.integracao_service import IntegracaoService, RespostaIntegracao

def test_integracao_sucesso(mocker):
    service = IntegracaoService()

    mocker.patch.object(
        service,
        "consultar_fonte_externa",
        return_value={
            "status": 200,
            "payload": {
                "clima": {"temp": 30},
                "governanca": {"indice": 0.85},
                "renda": {"media": 2500}
            }
        }
    )

    resposta = service.importar_dados(conexao_estavel=True)

    assert resposta.sucesso is True
    assert resposta.mensagem == "Dados atualizados"
    assert service.dados["clima"]["temp"] == 30
    assert service.dados["governanca"]["indice"] == 0.85
    assert service.ultima_atualizacao > 0

def test_falha_conectar_fonte_externa(mocker):
    service = IntegracaoService()

    mocker.patch.object(
        service,
        "consultar_fonte_externa",
        return_value={
            "status": 500,
            "payload": {
                "clima": {"temp": 0},
                "governanca": {"indice": 0},
                "renda": {"media": 0}
            }
        }
    )

    resposta = service.importar_dados(conexao_estavel=True)

    assert resposta.sucesso is False
    assert resposta.mensagem == "Dados não atualizados"

def test_falha_conectar_fonte_externa_status_200(mocker):
    service = IntegracaoService()

    mocker.patch.object(
        service,
        "consultar_fonte_externa",
        return_value={
            "status": 200,
            "payload": {
            }
        }
    )

    resposta = service.importar_dados(conexao_estavel=True)

    assert resposta.sucesso is False
    assert resposta.mensagem == "Dados não atualizados"

def test_instabilidade_internet(mocker):
    service = IntegracaoService()

    mocker.patch.object(
        service,
        "consultar_fonte_externa",
        return_value={
            "status": 200,
            "payload": {
                "clima": {"temp": 30},
                "governanca": {"indice": 0.85},
                "renda": {"media": 2500}
            }
        }
    )

    resposta = service.importar_dados(conexao_estavel=False)

    assert resposta.sucesso is False
    assert resposta.mensagem == "Dados não atualizados. Conexão Instável"

def test_envio_email_situacoes_climaticas_extremas(mocker):
    service = IntegracaoService()

    mocker.patch.object(
        service,
        "consultar_fonte_externa",
        return_value={
            "status": 200,
            "payload": {
                "clima": {
                    "temp": 42,
                    "uvi": 12,
                    "wind_gust": 80
                },
                "governanca": {"indice": 0.85},
                "renda": {"media": 2500}
            }
        }
    )

    resposta = service.importar_dados(conexao_estavel=True)

    assert resposta.sucesso is True
    assert "clima_extremo" in resposta.dados
    assert len(resposta.dados["clima_extremo"]) >= 2