from rota import Rotas
from itertools import permutations

class ForcaBruta:
    def __init__(self, locais):
        self.locais = locais
        sede = locais[0]      # 'A'
        resto = locais[1:] 

    def resolver(self):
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

        return melhor_nome_rota


class VizinhoMaisProximo:
    def __init__(self, locais):
        # guarda a lista de locais
        self.locais = locais


    def resolver(self):
        sede = self.locais[0]
        pendentes = list(self.locais[1:])
        sequencia = [sede]
        atual = sede

        while pendentes:
            mais_perto=None 
            menor_dist=None
            for local in pendentes:
                dist_comp=atual.distancia_ate(local)
                if  menor_dist == None or dist_comp < menor_dist:
                    menor_dist = dist_comp
                    mais_perto = local
            sequencia.append(mais_perto)
            pendentes.remove(mais_perto)
            atual = mais_perto 

        return Rotas(sequencia) 
    
    
