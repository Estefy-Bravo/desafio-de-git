class robot:
    def __init__(self, color, marca, modelo, bateria):
        self.color = color
        self.marca = marca
        self.modelo = modelo
        self.bateria = bateria(100)  
    
    def encender(self):
        print(f"Robot {self.marca} {self.modelo} encendido")
    
    def apagar(self):
        print(f"Robot {self.marca} {self.modelo} apagado")
    
    def enviar_señal(self):
        print(f"Robot {self.marca} recibiendo señal...")
