Problema 2- Veículos e seus atributos

class Veiculo:
    def _init_(self, marca, modelo):
        self.marca = marca
        self.modelo = modelo

    def exibir_info(self):
        print(f"Marca: {self.marca}")
        print(f"Modelo: {self.modelo}")


class Carro(Veiculo):
    def _init_(self, marca, modelo, numero_portas):
        super()._init_(marca, modelo)
        self.numero_portas = numero_portas

    def exibir_info(self):
        super().exibir_info()
        print(f"Número de portas: {self.numero_portas}")


class Moto(Veiculo):
    def _init_(self, marca, modelo, cilindradas):
        super()._init_(marca, modelo)
        self.cilindradas = cilindradas

    def exibir_info(self):
        super().exibir_info()
        print(f"Cilindradas: {self.cilindradas}")


Teste:

carro = Carro("Toyota", "Corolla", 4)
moto = Moto("Honda", "CG", 160)

carro.exibir_info()
print()
moto.exibir_info()
