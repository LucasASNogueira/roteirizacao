import time
import random
from local import*
from solvers import*

VERDE    = '\033[32m'
AMARELO  = '\033[33m'
VERMELHO = '\033[31m'
AZUL     = '\033[34m'
NEGRITO  = '\033[1m'
RESET    = '\033[0m'  

a = Local('A', 0, 0)
b = Local('B', 3, 4)
c = Local('C', 2, 5)
d = Local('D', 3, 3)
e = Local('E', 7, 1)
f = Local('F', 9, 6)

locais = [a,b,c,d,e,f]

t1 = VizinhoMaisProximo(locais)
resultado = t1.resolver()                      # aqui ele trabalha e devolve uma Rota

print(resultado)                               # A → D → B → C → E → F → A
print(f'{resultado.distancia_total():.2f}')    # 29.26

# teste força bruta
lista_teste_de_caminhos=[8,9,10,11,12]


"""
for i in range(0,len(lista_teste_de_caminhos)):
    lista_de_locais = []
    for j in range(0,lista_teste_de_caminhos[i]):
        lista_de_locais.append(Local(f'local {j}', random.randint(0,50), random.randint(0,50)))

    inicio = time.perf_counter()
    solver = ForcaBruta(lista_de_locais)
    resultado_fb = solver.resolver()                                       # ←
    fim = time.perf_counter()

    print(f'{RESET}{AZUL}Força bruta n={lista_teste_de_caminhos[i]}  tempo={fim - inicio:.3f} s  dist={resultado_fb.distancia_total():.2f}')   # ←
    print(resultado_fb)                                                     # ←


#teste Vizinho mais próximo

    inicio = time.perf_counter()
    solver = VizinhoMaisProximo(lista_de_locais)
    resultado = solver.resolver()
    fim = time.perf_counter()

    print(f'{RESET}{VERDE}n={lista_teste_de_caminhos[i]}  VMP  tempo={fim - inicio:.3f} s  dist={resultado.distancia_total():.2f}')   # ←
    print(resultado)                                                        # ←


    print(f'fim {RESET}')
"""

lista_VMP = [100, 200, 500, 1000, 2000, 5000]

for i in range(0, len(lista_VMP)):
    lista_de_locais = []
    for j in range(0, lista_VMP[i]):
        lista_de_locais.append(Local(f'local {j}', random.randint(0, 1000), random.randint(0, 1000)))   # ← 1000

    # teste Vizinho mais próximo
    inicio = time.perf_counter()
    solver = VizinhoMaisProximo(lista_de_locais)
    resultado = solver.resolver()
    fim = time.perf_counter()

    print(f'{VERDE}Teste {i + 1}  n={lista_VMP[i]}  VMP  tempo={fim - inicio:.3f} s  dist={resultado.distancia_total():.2f}{RESET}')   # ← lista_VMP

print('fim')