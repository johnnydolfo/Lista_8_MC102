class Personagem:
    def __init__(self, nome, classe_rpg,
                 nivel, vida, inventario=None):
        self.nome = nome
        self.classe_rpg = classe_rpg
        self.nivel = int(nivel)
        self.vida = int(vida)

        if inventario is None:
            self.inventario = []
        else:
            self.inventario = inventario


def salvar_jogo(personagem, filepath):
    inventario = ",".join(personagem.inventario)

    with open(filepath, "w", encoding="utf-8") as arq:
        arq.write(
            f"{personagem.nome};"
            f"{personagem.classe_rpg};"
            f"{personagem.nivel};"
            f"{personagem.vida};"
            f"{inventario}"
        )


def carregar_jogo(filepath):
    with open(filepath, "r", encoding="utf-8") as arq:
        linha = arq.readline()

    nome, classe, nivel, vida, itens = (
        linha.strip().split(";")
    )

    if itens == "":
        inventario = []
    else:
        inventario = itens.split(",")

    personagem = Personagem(
        nome,
        classe,
        int(nivel),
        int(vida),
        inventario
    )

    return personagem
