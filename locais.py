from itertools import permutations
import time
import random



class Local:
    def __init__(self, nome, coord_x, coord_y):
        self.nome = nome
        self.coord_x = coord_x
        self.coord_y = coord_y

    def distancia_ate(self, outra):
        dist = ((self.coord_x - outra.coord_x)**2 + (self.coord_y - outra.coord_y)**2)**0.5
        return dist

    def __repr__(self):
        return f"Local('{self.nome}', {self.coord_x}, {self.coord_y})"


class Rotas:
    def __init__(self, locais):
        self.locais=locais

    def __repr__(self):
        lista_de_nomes = []
        for i in range(0, len(self.locais)):
            lista_de_nomes.append(self.locais[i].nome)
        lista_de_nomes.append(self.locais[0].nome)

        return ' → '.join(lista_de_nomes)


    def distancia_total(self):
        total = 0
        for i in range(0, len(self.locais)-1):
            total += self.locais[i].distancia_ate(self.locais[i+1])
        total += self.locais[len(self.locais)-1].distancia_ate(self.locais[0])
        return total


class ForcaBruta:
    def __init__(self, locais):
        self.locais = locais
        sede = locais[0]      # 'A'
        resto = locais[1:] 

    def melhor_rota(self):
        sede = self.locais[0]
        resto = self.locais[1:]

        melhor_nome_rota = Rotas(self.locais)
        menor_rota = melhor_nome_rota.distancia_total()

        for ordem in permutations(resto):
            rota = Rotas([sede] + list(ordem))      # dentro do for
            dist = rota.distancia_total()           # dentro do for
            #print(rota)
            if dist < menor_rota:                   # dentro do for
                menor_rota = dist
                melhor_nome_rota = rota

        print(f'A menor rota é {melhor_nome_rota} com a distância {menor_rota:.2f}')
    
        
        
        



"""
# 1. Triângulo 3-4-5
t = Rotas([Local('T1', 0, 0), Local('T2', 3, 0), Local('T3', 3, 4)])
print(t.distancia_total())

# 2. Retângulo 5 x 2
r = Rotas([Local('R1', 0, 0), Local('R2', 5, 0), Local('R3', 5, 2), Local('R4', 0, 2)])
print(r.distancia_total())

# 3. Só dois pontos: vai e volta
v = Rotas([Local('V1', 0, 0), Local('V2', 6, 8)])
print(v.distancia_total())

# 4. O mesmo quadrado de antes, mas em ordem cruzada
x = Rotas([Local('X1', 0, 0), Local('X2', 1, 1), Local('X3', 1, 0), Local('X4', 0, 1)])
print(x.distancia_total())

# 5. Um ponto só (caso extremo)
u = Rotas([Local('U1', 4, 4)])
print(u.distancia_total())


q1 = Local('Q1', 0, 0)
q2 = Local('Q2', 1, 0)
q3 = Local('Q3', 1, 1)
q4 = Local('Q4', 0, 1)
quadrado = Rotas([q1, q2, q3, q4])
print(quadrado.distancia_total())
"""




a = Local('A', 0, 0)
b = Local('B', 3, 4)
c = Local('C', 2, 5)
d = Local('D', 3, 3)
e = Local('E', 7, 1)
f = Local('F', 9, 6)

"""
locais = [a, b, c, d, e, f]   # coloque os 6 aqui
print(locais)
for i in range(0, len(locais)):          # de fora: 1, 2, 3
    for j in range(0, len(locais)):      # de dentro: roda inteiro para CADA i
        print(f'A distância do ponto {locais[i].nome} até o {locais[j].nome} é igual a {locais[i].distancia_ate(locais[j]):>2}')



locais = ['A', 'B', 'C', 'D']
sede = locais[0]      # 'A'
resto = locais[1:] 

"""

# 6. Seus 6 locais, em duas ordens diferentes

#r1 = ForcaBruta([a, b, c, d, e, f])
locais = [a,b,c,d,e,f]
sede = locais[0]      # 'A'
resto = locais[1:] 


"""
inicio = time.perf_counter()
# ... o código que você quer medir ...
r1 = ForcaBruta(locais)
r1.melhor_rota()

fim = time.perf_counter()
print(f'Levou {fim - inicio:.3f} segundos')"""

lista_teste_de_caminhos=[8,9,10,11,12]


for i in range(0,len(lista_teste_de_caminhos)):
    lista_de_locais = []
    for j in range(0,lista_teste_de_caminhos[i]):
        lista_de_locais.append(Local(f'local {j}', random.randint(0,50), random.randint(0,50)))

    inicio = time.perf_counter()
    solver = ForcaBruta(lista_de_locais)
    solver.melhor_rota()
    fim = time.perf_counter()

    print(f'n={lista_teste_de_caminhos[i]}  tempo={fim - inicio:.3f} s')