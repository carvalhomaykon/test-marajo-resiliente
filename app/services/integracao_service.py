import time

class RespostaIntegracao:
    def __init__(self, sucesso, mensagem, dados=None, ultima_atualizacao=None):
        self.sucesso = sucesso
        self.mensagem = mensagem
        self.dados = dados
        self.ultima_atualizacao = ultima_atualizacao

class IntegracaoService:
    TEMPO_ATUALIZACAO = 5 * 60  # 5 minutos em segundos

    def __init__(self):
        self.dados = {}
        self.ultima_atualizacao = 0

    def consultar_fonte_externa(self):
        """
        Aqui futuramente você fará:
        - requests.get(...)
        - autenticação
        - mapeamento do JSON para o modelo interno
        """
        raise NotImplementedError("Implementar chamada HTTP real futuramente.")

    def importar_dados(self, conexao_estavel):
        if not conexao_estavel:
            return RespostaIntegracao(
                sucesso=False,
                mensagem="Dados não atualizados. Conexão Instável",
                ultima_atualizacao=self.ultima_atualizacao
            )

        # respeita intervalo mínimo
        tempo_atual = time.time()
        if tempo_atual - self.ultima_atualizacao < self.TEMPO_ATUALIZACAO:
            return RespostaIntegracao(
                sucesso=False,
                mensagem="Aguarde para a próxima atualização",
                ultima_atualizacao=self.ultima_atualizacao
            )

        try:
            resposta_api = self.consultar_fonte_externa()
            status = resposta_api.get("status")
            payload = resposta_api.get("payload")

            if status != 200:
                return RespostaIntegracao(
                    sucesso=False,
                    mensagem="Dados não atualizados",
                    ultima_atualizacao=self.ultima_atualizacao
                )

            if not payload:
                return RespostaIntegracao(
                    sucesso=False,
                    mensagem="Dados não atualizados",
                    ultima_atualizacao=self.ultima_atualizacao
                )

            self.dados = payload
            self.ultima_atualizacao = tempo_atual

            casos_extremos = self.consultar_situacoes_climaticas_extremas(self.dados)
            if casos_extremos:
                self.enviar_email_em_situacoes_climaticas_extremas()

            return RespostaIntegracao(
                sucesso=True,
                mensagem="Dados atualizados",
                dados=self.dados,
                ultima_atualizacao=self.ultima_atualizacao
            )

        except Exception:
            return RespostaIntegracao(
                sucesso=False,
                mensagem="Dados não atualizados",
                ultima_atualizacao=self.ultima_atualizacao
            )

    def consultar_situacoes_climaticas_extremas(self, dados):
        clima = dados.get("clima", {})

        extremos = []

        if clima.get("temp", 0) >= 40:
            extremos.append("Calor extremo (temp ≥ 40°C)")

        if clima.get("heat_index", 0) >= 42:
            extremos.append("Sensação térmica perigosa (heat_index ≥ 42°C)")

        if clima.get("uvi", 0) >= 11:
            extremos.append("Índice UV extremo (uvi ≥ 11)")

        if clima.get("temp", 99) <= 5:
            extremos.append("Frio extremo (temp ≤ 5°C)")

        if clima.get("rain_mm", 0) >= 30:
            extremos.append("Chuva intensa (rain ≥ 30mm/h)")

        if clima.get("wind_speed", 0) >= 50:
            extremos.append("Vento forte (wind_speed ≥ 50 km/h)")

        if clima.get("wind_gust", 0) >= 70:
            extremos.append("Rajadas extremas (wind_gust ≥ 70 km/h)")

        if clima.get("visibility", 9999) <= 500:
            extremos.append("Neblina densa (visibilidade ≤ 500m)")

        if clima.get("solar_irradiance", 0) >= 1000:
            extremos.append("Radiação solar extrema (≥ 1000 W/m²)")

        dados["clima_extremo"] = extremos
        return extremos

    def enviar_email_em_situacoes_climaticas_extremas(self):
        print ("Emails enviados")