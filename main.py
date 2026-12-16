import time
import random
from local import*
from solvers import*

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