#Crie uma classe funcionario onde podemos cadastrar setor, nome e cargo
#crie também um método que permita ao funcionario apresentar.

#%%

from rich import inspect
from rich import print
class Funcionario:

    #Atributos de classe
    #serve pra todos oobjetos dessa classe
    empresa = "Red Bull"

    def __init__(self, setor, nome, cargo):

        self.setor = setor #self vai ser substituido pelo nome do objeto que chamar
        self.nome = nome 
        self.cargo = cargo

    def apresentar(self) -> str:
        return f"Oi, meu nome é {self.nome}, sou da area de {self.setor} e tenho o cargo de {self.cargo} na empresa {self.__class__.empresa}"


pessoa1 = Funcionario("RH", "Vinicius", "Analista de pessoas")
pessoa2 = Funcionario("TI", "Joao", "Data Analyst")


pessoa1.apresentar()

inspect(pessoa1, methods=True) #dunder=True)
inspect(Funcionario)

# %%
#17) Crie a classe produto, onde  podemos cadastrar nome e preço. Crie
#também o metodo que mostre uma etiqueta de preço do produto

from rich import print
from rich.panel import Panel

class Produto:


    def __init__(self, produto, preco):
        ##Atributos de instancia
        self.nome = produto
        self.preco = preco


    def __str__(self):
       
        return f'{self.nome} custa R$ {self.preco:,.2f}'


    def mostrar_etiqueta(self):
        conteudo = f"{self.nome.center(30)}\n"
        conteudo += f"{'-' * 30}\n"

        precof = f"R$ {self.preco:,.2f}"
        conteudo += precof.center(30, '.')

        etiqueta = Panel(conteudo, title="Produto", width=34)
        print(etiqueta)

p1 = Produto("Iphone 17 Pro Max", 12000)
p2 = Produto("Geladeira Eletrolux", 4500)
p1.mostrar_etiqueta()
p2.mostrar_etiqueta()


# %%

#18)crie class churrasco, onde seja possivel informar
# quantas pessoas vao participar e mostre quantos de carne deve ser comprado
#custo total do churrasco e o preço por pessoa

class Churrasco:

    def __init__(self, titulo, pessoas, gramas):
        self.pessoas = pessoas
        self.gramas = gramas
        self.titulo = titulo
        self.calculo_churrasco()

    def calculo_churrasco(self):
        self.gramas_carne = self.gramas * self.pessoas
        self.kgs_carne = self.gramas_carne / 1000
        self.custo_churrasco = self.kgs_carne * 82.5
        self.valor_individual = self.custo_churrasco / self.pessoas

    def __str__(self):
        return(
            f"--------------{self.titulo}--------------\n"
            f"Churrasco -> para {self.pessoas} pessoas \n"
            f"Qntd. carne -> {self.kgs_carne} kg \n"
            f"Total churrasco -> {self.custo_churrasco:,.2f}\n"
            f"Preço por pessoa -> {self.valor_individual:,.2f} por pessoa"
        )

# %%
Churras_turma_1 = Churrasco("Churras dos Amigos", 25, 600)
Churras_turma_2= Churrasco("festa dia 12", 40, 600)


# %%
print(Churras_turma_1)
# %%2
print(Churras_turma_2)
# %%
 #%%
from rich import print
from rich.panel import Panel


class Churrasco:
    consumo_padrao:float = 0.4   # kg por pessoa (chutei 400g)
    preco_kg: float = 55          # R$/kg (chutei o mesmo valor de antes)

    def __init__(self, titulo, quant):
        self.titulo = titulo
        self.participantes = quant

    def __str__(self):
        return f"Esse é {self.titulo} com {self.participantes} pessoas participando."

    def calcular_qtd_carne(self) -> float:
        return self.participantes * Churrasco.consumo_padrao

    def calcular_custo_total(self) -> float:
        return self.calcular_qtd_carne() * self.__class__.preco_kg

    def calcular_custo_individual(self) -> float:
        return self.calcular_custo_total() / self.participantes

    def analisar(self):
        conteudo = f"Analisando [green]{self.titulo}[/] com [blue]{self.participantes} convidados[/]"
        conteudo += f"\nCada participante comerá {Churrasco.consumo_padrao}Kg e cada Kg custa R${Churrasco.preco_kg:,.2f}"
        conteudo += f"\nRecomendo comprar [green]{self.calcular_qtd_carne():.3f}Kg[/] de carne"
        conteudo += f"\nO custo total será de R${self.calcular_custo_total():,.2f}"
        conteudo += f"\nCada pessoa pagará [yellow]R$ {self.calcular_custo_individual():,.2f}[/] para participar"

        painel = Panel(conteudo, title=self.titulo)
        print(painel)



c1 = Churrasco(titulo="Churras dos Amigos", quant=15)
f2 = Churrasco(titulo="Festa de fim de ano", quant=80)
c1.analisar()
f2.analisar()

# %%
#19) Crie uma classe Livro, que vai simular a passagem de paginas de um livro considerando também se o osuário chegou
# ao fim da leitura.

from rich import print
from rich.panel import Panel

class Livro:

    def __init__(self, livro, qtd_paginas, paginas_lidas = 0):
        self.livro = livro
        self.paginas = qtd_paginas
        self.paginas_lidas = paginas_lidas

    def passar_pagina(self, passar_paginas):

     if self.paginas_lidas == self.paginas and passar_paginas > 0:
            print("Você já terminou o livro! Parabéns, o que achou do livro?")

     else:
        self.paginas_lidas = max(0, min(self.paginas_lidas + passar_paginas, self.paginas))
        print(f"Você está na página [{self.paginas_lidas}/{self.paginas}] do livro! Foram passadas {passar_paginas} páginas.")


    def mostrar_livro(self):
        conteudo = f"{self.livro.center(34)}\n"
        conteudo += f"\nQuantidade de paginas: {self.paginas}"
        conteudo += f"\n[yellow]Paginas lidas: {self.paginas_lidas}/{self.paginas}[/]"
        conteudo += f"\n[green]Faltam {self.paginas - self.paginas_lidas} para finalizar a leitura!"
        etiqueta = Panel(conteudo, title="Livro", width=40)
        print(etiqueta)


livro1= Livro("Armas da Persuasão", 573)
livro1.passar_pagina(124)
livro1.mostrar_livro()
livro1.passar_pagina(-1)
livro1.passar_pagina(44)
livro1.passar_pagina(140)
livro1.passar_pagina(140)
livro1.passar_pagina(120)
livro1.mostrar_livro()
livro1.passar_pagina(6)
livro1.passar_pagina(1)

# %%
