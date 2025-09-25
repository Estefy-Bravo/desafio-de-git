class Control:
    
    def __init__(self, boton1, boton2):
        """Inicializa el control remoto"""
        self.boton1 = False
        self.boton2 = False
    
    def encender(self):
        """Enciende el control remoto"""
        print("Control encendido")
    
    def apagar(self):
        """Apaga el control remoto"""  
        print("Control apagado")
        self.boton1 = False
        self.boton2 = False
    
    def enviar_señal(self):
        """Envía una señal al robot"""
        if self.boton1:
            print("Señal del botón 1 enviada")
        if self.boton2:
            print("Señal del botón 2 enviada")
        if not self.boton1 and not self.boton2:
            print("No hay botones presionados")



