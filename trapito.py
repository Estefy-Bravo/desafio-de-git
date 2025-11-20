class Robot2(robot):
    def __init__(self, color, marca, modelo, prupito):
        super().__init__(color, marca, modelo)  
        self.prupito = prupito  
    
    def limpiar(self):
        print(f"Robot2 limpiando con {self.prupito}")



