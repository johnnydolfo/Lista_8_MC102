class Produto:
    def _init_(self, id, nome, preco, quantidade):
        self.id = id
        self.nome = nome
        self.preco = float(preco)
        self.quantidade = int(quantidade)

class Estoque:
    def _init_(self):
        self.lista = []
    
    def adicionar_produto(self, produto):
        self.lista.append(produto)

    def salvar_estoque(self, filename):
        file = open(filename, "w", encoding="utf-8")
        for i in self.lista:        
            file.write(f"{i.id};{i.nome};{i.preco};{i.quantidade}\n")
        file.close()

    def carregar_estoque(self, filename):
        self.lista = []
        file = open(filename, "r", encoding="utf-8")
        for linha in file:
            id, nome, preco, quantidade = linha.strip().split(";")
            produto = Produto(id,nome,preco,quantidade)
            self.lista.append(produto)
        file.close()