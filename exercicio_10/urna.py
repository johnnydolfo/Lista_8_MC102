class Candidato:
    def __init__(self, numero, nome, votos=0):
        self.numero = numero
        self.nome = nome
        self.votos = votos


class UrnaEletronica:
    def __init__(
            self,
            arquivo_auditoria="auditoria.txt"):
        self.candidatos = {}
        self.arquivo_auditoria = arquivo_auditoria

    def cadastrar_candidato(self, candidato):
        self.candidatos[candidato.numero] = candidato

    def votar(self, numero):
        if numero not in self.candidatos:
            print("Candidato não encontrado.")
            return

        with open(
                self.arquivo_auditoria,
                "a",
                encoding="utf-8") as arq:

            arq.write(
                f"Voto computado para: "
                f"{numero}\n"
            )

    def gerar_resultado_txt(self, arq_saida):
        for candidato in self.candidatos.values():
            candidato.votos = 0

        with open(
                self.arquivo_auditoria,
                "r",
                encoding="utf-8") as arq:

            for linha in arq:
                numero = int(
                    linha.strip().split(": ")[1]
                )

                candidato = self.candidatos.get(numero)

                if candidato:
                    candidato.votos += 1

        ranking = sorted(
            self.candidatos.values(),
            key=lambda c: c.votos,
            reverse=True
        )

        with open(
                arq_saida,
                "w",
                encoding="utf-8") as arq:

            for candidato in ranking:
                arq.write(
                    f"{candidato.numero};"
                    f"{candidato.nome};"
                    f"{candidato.votos}\n"
                )