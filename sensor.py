class Sensor:
    
    def __init__(self, tipo):
        self.tipo = tipo
    
    def escuchar(self):
        """Método que simula la lectura de datos del sensor"""
        print(f"Sensor de {self.tipo} está escuchando...")
        print(f"Datos detectados por el sensor de {self.tipo}")
