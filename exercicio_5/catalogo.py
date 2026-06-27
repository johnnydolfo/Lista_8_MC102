class Midia:
    def __init__(self, titulo, ano, genero):
        self.titulo = titulo
        self.ano = int(ano)
        self.genero = genero


class Filme(Midia):
    def __init__(self, titulo, ano,
                 genero, duracao_minutos):
        super().__init__(titulo, ano, genero)
        self.duracao_minutos = int(duracao_minutos)


class Serie(Midia):
    def __init__(self, titulo, ano,
                 genero, temporadas):
        super().__init__(titulo, ano, genero)
        self.temporadas = int(temporadas)


class Catalogo:
    def __init__(self):
        self.midias = []

    def adicionar_midia(self, midia):
        self.midias.append(midia)

    def salvar_catalogo(self, caminho):
        with open(caminho, "w", encoding="utf-8") as arq:
            for midia in self.midias:
                if isinstance(midia, Filme):
                    arq.write(
                        f"FILME;"
                        f"{midia.titulo};"
                        f"{midia.ano};"
                        f"{midia.genero};"
                        f"{midia.duracao_minutos}\n"
                    )

                elif isinstance(midia, Serie):
                    arq.write(
                        f"SERIE;"
                        f"{midia.titulo};"
                        f"{midia.ano};"
                        f"{midia.genero};"
                        f"{midia.temporadas}\n"
                    )

    def carregar_catalogo(self, caminho):
        self.midias = []

        with open(caminho, "r", encoding="utf-8") as arq:
            for linha in arq:
                tipo, titulo, ano, genero, extra = (
                    linha.strip().split(";")
                )

                if tipo == "FILME":
                    midia = Filme(
                        titulo,
                        int(ano),
                        genero,
                        int(extra)
                    )

                else:
                    midia = Serie(
                        titulo,
                        int(ano),
                        genero,
                        int(extra)
                    )

                self.midias.append(midia)