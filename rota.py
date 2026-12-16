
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
