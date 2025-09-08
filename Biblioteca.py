Acervo = []
class Livro:
    def __init__(self, titulo, autor, genero, quantidade):
        self.titulo = titulo
        self.autor = autor
        self.genero = genero
        self.quantidade = quantidade
    def cadastrar_livro(self): # identico ao do professor, mas não consigo rodar para testar!!
        novo_livro = Livro(self.titulo, self.autor, self.genero, self.quantidade) #como deixar interativo? a pessoa inserir e ir para lissta (acervo)
        Acervo.append(novo_livro)
        print ('Cadastrado com sucesso')

    def listar_livros(): #de que modo esse comando é testado?
    print ()
    for livro in Acervo:
        print(livro)

# cadastro de livro
livro1 = Livro('Habitos atômicos' , 'James Clear', 'AutoAjuda', '3')
print(livro1.titulo)
print(livro1.autor)
print(livro1.genero)
print(livro1.quantidade)