def resolver(self):            # antes: def melhor_rota(self):
    sede = self.locais[0]
    resto = self.locais[1:]

    melhor_nome_rota = Rotas(self.locais)
    menor_rota = melhor_nome_rota.distancia_total()

    for ordem in permutations(resto):
        rota = Rotas([sede] + list(ordem))
        dist = rota.distancia_total()
        if dist < menor_rota:
            menor_rota = dist
            melhor_nome_rota = rota

    return melhor_nome_rota    # antes: print(f'A menor rota é ...')