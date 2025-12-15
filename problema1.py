Problema 1- Publicações

class Publicacao:
    def _init_(self, titulo, ano_publicacao):
        self.titulo = titulo
        self.ano_publicacao = ano_publicacao

    def descrever(self):
        print(f"Título: {self.titulo}")
        print(f"Ano de publicação: {self.ano_publicacao}")


class Livro(Publicacao):
    def _init_(self, titulo, ano_publicacao, autor):
        super()._init_(titulo, ano_publicacao)
        self.autor = autor

    def descrever(self):
        super().descrever()
        print(f"Autor: {self.autor}")


class Revista(Publicacao):
    def _init_(self, titulo, ano_publicacao, edicao):
        super()._init_(titulo, ano_publicacao)
        self.edicao = edicao

    def descrever(self):
        super().descrever()
        print(f"Edição: {self.edicao}")
 
Teste:

livro = Livro("Python Básico", 2023, "João Silva")
revista = Revista("Tecnologia Hoje", 2024, 45)

livro.descrever()
print()
revista.descrever()
