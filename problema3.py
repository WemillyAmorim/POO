Problema 3- Sistema de funcionários (Polimorfismo)

class Funcionario:
    def _init_(self, nome, salario_base):
        self.nome = nome
        self.salario_base = salario_base

    def calcular_salario(self):
        return self.salario_base


class Gerente(Funcionario):
    def _init_(self, nome, salario_base, bonus):
        super()._init_(nome, salario_base)
        self.bonus = bonus

    def calcular_salario(self):
        return self.salario_base + self.bonus


class Programador(Funcionario):
    def _init_(self, nome, salario_base, horas_extras, valor_hora_extra):
        super()._init_(nome, salario_base)
        self.horas_extras = horas_extras
        self.valor_hora_extra = valor_hora_extra

    def calcular_salario(self):
        return self.salario_base + (self.horas_extras * self.valor_hora_extra)

Teste: 

funcionarios = [
    Gerente("Ana", 5000, 1500),
    Programador("Carlos", 4000, 20, 50),
    Programador("Marina", 4500, 10, 60)
]

for f in funcionarios:
    print(f"Funcionário: {f.nome}")
    print(f"Salário: R$ {f.calcular_salario()}")
    print()
