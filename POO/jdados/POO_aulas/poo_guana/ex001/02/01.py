# declaração da classe

# ## metodo construtor: é o método que roda automaticamente na hora que você cria um objeto (instancia a classe). Serve
# para definir o estado inicial dele, ou seja, os atributos de instância.
##EX:
# Cada objeto criado já nasce com nome e idade próprios.

# Dá pra receber valores já na criação:
# Detalhe: o self é o próprio objeto que está sendo criado, é por ele que você prende os atributos a esse objeto específico.

class Gafanhoto:
    def __init__(self):             #metodo construtor --->> metodo na hr de instanciar
        ##atributos de instancia
        self.nome = ""
        self.idade = 0

    #metodos de instância
    def aniversario(self):
        self.idade = self.idade + 1


    def mensagem(self):
        return f"{self.nome} é Gafanhoto e tem {self.idade} anos de idade"



#declaração do objeto
#g1 é o objeto
g1 = Gafanhoto() #chamada do metodo construtor
g1.nome = "Maria" ##atributo
g1.idade = 17 ##atributo
print(g1.mensagem())


##self ele substitui pelo objeto que foi instanciado tipo g1, g2, self.idade (pode ser g1.idade sacou?)

#instanciando objeto 2

g2 = Gafanhoto() 
g2.nome = "Joao" #(atributo)
g2.idade = 30  #(atributo)
g1.aniversario() ###metodo

print(g2.mensagem())
print(g1.mensagem())

