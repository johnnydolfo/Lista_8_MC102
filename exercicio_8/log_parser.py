class LogParser:
    def __init__(self):
        self.alertas = []

    def analisar_arquivo(self, arq_entrada):
        self.alertas = []

        with open(arq_entrada, "r", encoding="utf-8") as arq:
            for linha in arq:
                partes = linha.strip().split(" - ")

                if len(partes) < 3:
                    continue

                nivel = partes[0]
                mensagem = partes[2]

                if nivel in ["ERROR", "CRITICAL"]:
                    self.alertas.append(
                        (nivel, mensagem)
                    )

    def gerar_relatorio(self, arq_saida):
        with open(arq_saida, "w", encoding="utf-8") as arq:
            arq.write(
                f"RELATÓRIO DE ALERTAS "
                f"({len(self.alertas)} encontrados)\n"
            )

            arq.write(
                "------------------------------\n"
            )

            for nivel, mensagem in self.alertas:
                arq.write(
                    f"[{nivel}] {mensagem}\n"
                )