from abc import ABC

class DispositivoElectronico(ABC):
    def __init__(self, marca: str, modelo: str):
        self.marca = marca
        self.modelo = modelo
        self.__encendido = False   # encapsulación

    def esta_encendido(self) -> bool:
        return self.__encendido

    def _cambiar_estado(self, estado: bool):
        self.__encendido = estado

    def encender(self) -> str:
        if not self.esta_encendido():
            self._cambiar_estado(True)
            return f"{self.marca} {self.modelo} → encendido"
        return "Ya está encendido"

    @abstractmethod
    def encender_especifico(self) -> str:
        """Cada dispositivo implementa su forma particular de encenderse"""
        pass


# Demostración rápida
if __name__ == "__main__":
    disp1 = Telefono("Samsung", "Galaxy S23")
    disp2 = Computadora("HP", "Pavilion")

    for disp in [disp1, disp2]:
        print(disp.encender())
        print(disp.encender_especifico())
        print("-" * 35)
