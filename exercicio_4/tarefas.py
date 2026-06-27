class Tarefa:
    def __init__(self, titulo, descricao,
                 prioridade, concluida=False):
        self.titulo = titulo
        self.descricao = descricao
        self.prioridade = prioridade
        self.concluida = concluida


class ListaTarefas:
    def __init__(self):
        self.tarefas = []

    def adicionar(self, tarefa):
        self.tarefas.append(tarefa)

    def obter_tarefa(self, titulo):
        for tarefa in self.tarefas:
            if tarefa.titulo == titulo:
                return tarefa
        return None

    def concluir(self, titulo):
        tarefa = self.obter_tarefa(titulo)

        if tarefa:
            tarefa.concluida = True

    def salvar(self, filename):
        with open(filename, "w", encoding="utf-8") as arq:
            for tarefa in self.tarefas:
                arq.write(
                    f"{tarefa.titulo};"
                    f"{tarefa.descricao};"
                    f"{tarefa.prioridade};"
                    f"{tarefa.concluida}\n"
                )

    def carregar(self, filename):
        self.tarefas = []

        with open(filename, "r", encoding="utf-8") as arq:
            for linha in arq:
                titulo, descricao, prioridade, concluida = (
                    linha.strip().split(";")
                )

                concluida = concluida == "True"

                tarefa = Tarefa(
                    titulo,
                    descricao,
                    prioridade,
                    concluida
                )

                self.tarefas.append(tarefa)