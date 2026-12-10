for i in range(0, len(self.locais)):
            lista_de_nomes.append(self.locais[i].nome)
        l_poss_cami = list(permutations(lista_de_nomes))
        l_dist_cami = list(permut)
        for i in range(0,len(l_poss_cami)):
            print(l_poss_cami[i])


    def melhor_rota(self):
        rota_ini = Rotas(self.locais[0] + self.locais[1:])
        menor_rota = rota_ini.distancia_total()
        melhor_nome_rota = rota_ini
        for ordem in permutations(self.locais[1:]):
            rota = list(Rotas(ordem))
        rota = self.locais[0]+rota
        if rota.distancia_total() < menor_rota:
            menor_rota = rota.distancia_total()
            melhor_nome_rota = rota
        #print(rota, f'{rota.distancia_total():.2f}')
        print(f'A menor rota é {melhor_nome_rota} com a distância {menor_rota:.2f}')
