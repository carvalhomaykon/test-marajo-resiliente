from app.models.file import File
from app.models.enum_tipo_pessoa import TipoPessoa

class RespostaUpload:
    def __init__(self, sucesso, mensagem):
        self.sucesso = sucesso
        self.mensagem = mensagem

class UploadService:
    CAPACIDADE_MAXIMA = 1000

    def __init__(self):
        self.requisicoes_ativas = 0
        self.fila = []

    def upload_arquivo(self, user, file, conexao_estavel):
        
        autorizacao = verificar_autorizacao(user, file)
        if autorizacao.sucesso is False:
            return autorizacao

        conexao = verificar_conexao(conexao_estavel)
        if conexao.sucesso is False:
            return conexao

        tamanho_ok = verificar_tamanho_arquivo(file.tipo, file.tamanho)
        if tamanho_ok.sucesso is False:
            return tamanho_ok

        if self.requisicoes_ativas >= self.CAPACIDADE_MAXIMA:
            self.fila.append((user, file))
            return RespostaUpload(
                sucesso=True,
                mensagem="O seu arquivo será armazenado em poucos minutos"
            )
        
        return RespostaUpload(
            sucesso=True,
            mensagem="Arquivo anexado com sucesso"
        )
            
def verificar_autorizacao(user, file):
    if file.user.id == user.id:
        return RespostaUpload(
            sucesso=True,
            mensagem="Usuário autorizado (proprietário)"
        )

    if (user.tipo_pessoa == TipoPessoa.ADMIN):
        return RespostaUpload(
            sucesso=True,
            mensagem="Usuário autorizado (admin)"
        )

    return RespostaUpload(
        sucesso=False,
        mensagem="Usuário sem autorização para acessar esses aquivos."
    )

def verificar_conexao(conexao_estavel):
    if not conexao_estavel:
        return RespostaUpload(
            sucesso=False,
            mensagem="Falha no upload. Verifique sua conexão e tente novamente"
        )
    
    return RespostaUpload(sucesso=True, mensagem="Conexão estável")

def verificar_tamanho_arquivo(tipo, tamanho):
    LIMITES = {
        "pdf": 10 * 1024,   # 10 MB
        "jpg": 5 * 1024,    # 5 MB
        "png": 5 * 1024,
        "mp4": 200 * 1024,  # 200 MB
        "mp3": 20 * 1024,
    }

    if tipo not in LIMITES:
        return RespostaUpload(
            sucesso=False,
            mensagem=f"Tipo de arquivo '{tipo}' não permitido"
        )

    limite = LIMITES[tipo]

    if tamanho > limite:
        return RespostaUpload(
            sucesso=False,
            mensagem=f"O arquivo excede o tamanho máximo permitido ({limite} KB)"
        )
    
    return RespostaUpload(
        sucesso=True,
        mensagem="Arquivo permitido."
    )
