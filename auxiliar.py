
import time
import random
from local import*
from solvers import*


def menu():
    while True:
        print('\nBem vindo ao laboratório de teste para código digite o valor desejado para testar solver de interesse:')
        print('1 - Força bruta')
        print('2 - Vizinho mais próximo')
        print('3 - Comparação')
        opcao = input('Escolha: ')

        match opcao:
            case '1':
                somar()
            case '2':
                multiplicar()
            case '0':
                break
            case _:
                print('Opção inválida')

menu()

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