from dataclasses import dataclass

@dataclass
class Livro:
    titulo: str
    autor: str
    ano: int
    preco: float

livro1 = Livro('Vida da Miseria','Vitor', 1987, 35.99)
livro2 = Livro('O meu primeiro milhão', 'sociologo Raiam Santos', 2022, 359.80)
livro3 = Livro('Sociedade Industrial e suas Consequencias', 'ted kaczynski', 2006, 786.99)
livros = [livro1, livro2, livro3]

# Desafio I
def recente(Livro):
    if Livro.ano > 2020:
        return "True"
    return "False"

# Desafio II
def caro(Livro):
    soma = 0
    tamanho = len(livros)
    for livro in livros:
        soma += livro.preco
    media = soma/tamanho
    if Livro.preco > media:
        return "Caro"
    return "Barato"

print('Vida da Miseria')
print(recente(livro1))
print(caro(livro1))

print('O meu primeiro milhão')
print(recente(livro2))
print(caro(livro2))

print('Sociedade Industrial e suas Consequencias')
print(recente(livro3))
print(caro(livro3))