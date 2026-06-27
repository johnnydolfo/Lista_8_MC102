class Contato:
    def __init__(self, nome, telefone, email):
        self.nome = nome
        self.telefone = telefone
        self.email = email


class Agenda:
    def __init__(self):
        self.contatos = []

    def adicionar_contato(self, contato):
        self.contatos.append(contato)

    def salvar_contatos(self, filename):
        with open(filename, "w", encoding="utf-8") as arq:
            for contato in self.contatos:
                arq.write(
                    f"{contato.nome};"
                    f"{contato.telefone};"
                    f"{contato.email}\n"
                )

    def carregar_contatos(self, filename):
        self.contatos = []

        with open(filename, "r", encoding="utf-8") as arq:
            for linha in arq:
                nome, telefone, email = (
                    linha.strip().split(";")
                )

                contato = Contato(
                    nome,
                    telefone,
                    email
                )

                self.contatos.append(contato)