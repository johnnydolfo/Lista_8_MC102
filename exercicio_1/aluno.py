import os

class Aluno:
    def _init_ (self, nome, nota1, nota2):
        self.nome = nome
        self.nota1 = float(nota1)
        self.nota2 = float(nota2)

    def calcular_media(self):
        return (self.nota1 + self.nota2)/2

def salvar_aluno(aluno, filename):
    arquivo = open(f"{filename}.txt", "a", encoding="utf-8")
    arquivo.write(f"{aluno.nome},{aluno.nota1},{aluno.nota2}\n")
    arquivo.close()

def listar_aprovados(filename):
    l = []
    arquivo = open(f"{filename}.txt", "r", encoding="utf-8")
    for linha in arquivo:
        nome, nota1, nota2 = linha.strip().split(",")
        aluno = Aluno(nome, nota1, nota2)
        l.append((nome, aluno.calcular_media()))
    return([A[0] for A in l if A[1]>=7.0])