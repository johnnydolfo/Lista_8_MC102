class ContaBancaria:
    def __init__(self, titular, saldo=0.0):
        self.titular = titular
        self.saldo = float(saldo)

    def depositar(self, valor):
        self.saldo += valor

        with open("transacoes.log", "a", encoding="utf-8") as arq:
            arq.write(
                f"{self.titular}: DEPÓSITO de {valor:.2f} | "
                f"Saldo Atual: {self.saldo:.2f}\n"
            )

    def sacar(self, valor):
        if valor <= self.saldo:
            self.saldo -= valor

            with open("transacoes.log", "a", encoding="utf-8") as arq:
                arq.write(
                    f"{self.titular}: SAQUE de {valor:.2f} | "
                    f"Saldo Atual: {self.saldo:.2f}\n"
                )
        else:
            print("Saldo insuficiente.")


class GerenciadorContas:
    def __init__(self):
        self.contas = []

    def adicionar_conta(self, conta):
        self.contas.append(conta)

    def obter_conta(self, titular):
        for conta in self.contas:
            if conta.titular == titular:
                return conta
        return None

    def salvar_contas(self, caminho):
        with open(caminho, "w", encoding="utf-8") as arq:
            for conta in self.contas:
                arq.write(
                    f"{conta.titular};{conta.saldo:.2f}\n"
                )

    def carregar_contas(self, caminho):
        self.contas = []

        with open(caminho, "r", encoding="utf-8") as arq:
            for linha in arq:
                titular, saldo = linha.strip().split(";")
                conta = ContaBancaria(titular, float(saldo))
                self.contas.append(conta)