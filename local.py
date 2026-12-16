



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



    
        
        
        

