Problema 4- Contas Bancárias

class Conta:
    def _init_(self, titular, numero_conta, saldo):
        self.titular = titular
        self.numero_conta = numero_conta
        self.saldo = saldo

    def depositar(self, valor):
        self.saldo += valor

    def sacar(self, valor):
        if valor <= self.saldo:
            self.saldo -= valor
        else:
            print("Saldo insuficiente")

    def extrato(self):
        print(f"Titular: {self.titular}")
        print(f"Conta: {self.numero_conta}")
        print(f"Saldo: R$ {self.saldo}")

Conta poupança:

class ContaPoupanca(Conta):
    def render_juros(self, taxa):
        self.saldo += self.saldo * (taxa / 100)

    def sacar(self, valor):
        if valor <= self.saldo:
            self.saldo -= valor
        else:
            print("Saldo insuficiente na poupança")

Conta corrente:

class ContaCorrente(Conta):
    def _init_(self, titular, numero_conta, saldo, limite_cheque_especial):
        super()._init_(titular, numero_conta, saldo)
        self.limite_cheque_especial = limite_cheque_especial

    def sacar(self, valor):
        if valor <= self.saldo + self.limite_cheque_especial:
            self.saldo -= valor
        else:
            print("Limite excedido")


Teste:

poupanca = ContaPoupanca("Lucas", "123", 1000)
corrente = ContaCorrente("Paula", "456", 500, 300)

poupanca.sacar(1200)
poupanca.render_juros(5)
poupanca.extrato()

print()

corrente.sacar(700)
corrente.extrato()