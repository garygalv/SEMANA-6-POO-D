class Computadora(DispositivoElectronico):
    def encender_especifico(self) -> str:
        if not self.esta_encendido():
            return f"Computadora {self.marca} {self.modelo}: cargando Windows/Linux..."
        return "Ya encendido"
