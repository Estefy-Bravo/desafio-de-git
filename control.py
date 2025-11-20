class Control:
    
    def __init__(self, boton1, boton2):
        self.boton1 = False
        self.boton2 = False
    
    def encender(self):
        print("Control encendido")
    
    def apagar(self):  
        print("Control apagado")
        self.boton1 = False
        self.boton2 = False
    
    def enviar_señal(self):
        if self.boton1:
            print("Señal del botón 1 enviada")
        if self.boton2:
            print("Señal del botón 2 enviada")
        if not self.boton1 and not self.boton2:
            print("No hay botones presionados")



