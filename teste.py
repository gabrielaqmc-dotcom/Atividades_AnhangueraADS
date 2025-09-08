Acervo = []
class Livro:
    def __init__(self, titulo, autor, genero, quantidade):
        self.titulo = titulo
        self.autor = autor
        self.genero = genero
        self.quantidade = quantidade
    def __str__(self):
        return f"{self.titulo} - {self.autor} ({self.genero}) | Qtde: {self.quantidade}"


def cadastrar_livro():
    titulo = input ('Digite o titulo: ')
    autor = input ('Digite o autor: ')
    genero = input ('Digite o genero: ')
    quantidade = input ('Digite o quantidade: ')

    livro3 = Livro(titulo, autor, genero, quantidade)
    Acervo.append(livro3)
    print(f"O livro '{Titulo}' foi cadastrado com sucesso.")



livro1 = Livro('Hoje', 'amanha', 'amor', '3')
print(livro1)

livro2 = Livro('Hoje', 'amanha', 'amor', '3')
print(livro2)



