for i in range(0, len(self.locais)):
            lista_de_nomes.append(self.locais[i].nome)
        l_poss_cami = list(permutations(lista_de_nomes))
        l_dist_cami = list(permut)
        for i in range(0,len(l_poss_cami)):
            print(l_poss_cami[i])