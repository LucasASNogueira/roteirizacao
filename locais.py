import math

class Local:
    def __init__(self, nome, coord_x,coord_y):
        self.nome=nome
        self.coord_x=coord_x
        self.coord_y=coord_y

    def distancia_ate(self, outra):
        dist = ((self.coord_x - outra.coord_x)**2 + (self.coord_y - outra.coord_y)**2)**0.5
        return dist

    def __repr__(self):
        return f"Local('{self.nome}', {self.coord_x}, {self.coord_y})"


a = Local('A', 0, 0)
b = Local('B', 3, 4)
c = Local('C', 2, 5)
d = Local('D', 3, 3)
e = Local('E', 7, 1)
f = Local('F', 9, 6)



locais = [a, b, c, d, e, f]   # coloque os 6 aqui
print(locais)
for i in range(0, len(locais)):          # de fora: 1, 2, 3
    for j in range(0, len(locais)):      # de dentro: roda inteiro para CADA i
        print(f'A distância do ponto {locais[i].nome} até o {locais[j].nome} é igual a {locais[i].distancia_ate(locais[j]):>2}')

