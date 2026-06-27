class Livro:
    def __init__(self, id, titulo,
                 autor, disponivel=True):
        self.id = id
        self.titulo = titulo
        self.autor = autor
        self.disponivel = disponivel


class Usuario:
    def __init__(self, id, nome):
        self.id = id
        self.nome = nome
        self.livros_emprestados = []


class SistemaBiblioteca:
    def __init__(self):
        self.livros = {}
        self.usuarios = {}

    def cadastrar_livro(self, livro):
        self.livros[livro.id] = livro

    def cadastrar_usuario(self, usuario):
        self.usuarios[usuario.id] = usuario

    def obter_livro(self, id_livro):
        return self.livros.get(id_livro)

    def obter_usuario(self, id_usuario):
        return self.usuarios.get(id_usuario)

    def realizar_emprestimo(
        self,
        id_usuario,
        id_livro
    ):
        usuario = self.obter_usuario(id_usuario)
        livro = self.obter_livro(id_livro)

        if usuario and livro and livro.disponivel:
            usuario.livros_emprestados.append(livro)
            livro.disponivel = False

    def salvar_dados(
        self,
        arq_livros,
        arq_usuarios
    ):
        with open(
            arq_livros,
            "w",
            encoding="utf-8"
        ) as arq:

            for livro in self.livros.values():
                arq.write(
                    f"{livro.id};"
                    f"{livro.titulo};"
                    f"{livro.autor};"
                    f"{livro.disponivel}\n"
                )

        with open(
            arq_usuarios,
            "w",
            encoding="utf-8"
        ) as arq:

            for usuario in self.usuarios.values():
                ids = []

                for livro in usuario.livros_emprestados:
                    ids.append(livro.id)

                livros = "|".join(ids)

                arq.write(
                    f"{usuario.id};"
                    f"{usuario.nome};"
                    f"{livros}\n"
                )

    def carregar_dados(
        self,
        arq_livros,
        arq_usuarios
    ):
        self.livros = {}
        self.usuarios = {}

        with open(
            arq_livros,
            "r",
            encoding="utf-8"
        ) as arq:

            for linha in arq:
                id, titulo, autor, disp = (
                    linha.strip().split(";")
                )

                livro = Livro(
                    id,
                    titulo,
                    autor,
                    disp == "True"
                )

                self.cadastrar_livro(livro)

        with open(
            arq_usuarios,
            "r",
            encoding="utf-8"
        ) as arq:

            for linha in arq:
                dados = linha.strip().split(";")

                id_usuario = dados[0]
                nome = dados[1]

                usuario = Usuario(
                    id_usuario,
                    nome
                )

                if len(dados) > 2 and dados[2] != "":
                    ids_livros = dados[2].split("|")

                    for id_livro in ids_livros:
                        livro = self.livros.get(id_livro)

                        if livro:
                            usuario.livros_emprestados.append(
                                livro
                            )

                self.cadastrar_usuario(usuario)