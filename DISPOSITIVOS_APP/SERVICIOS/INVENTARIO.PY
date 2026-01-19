from typing import List
try:
    # Prefer package-relative import when running as part of the package
    from ..modelos.dispositivo import DispositivoElectronico
except Exception:
    # Fallback for scripts or IDEs where package context is different
    from modelos.dispositivo import DispositivoElectronico  # type: ignore


class InventarioDispositivos:
    """
    Clase que gestiona un inventario de dispositivos electrónicos.
    - Encapsulación: lista privada __dispositivos
    - Polimorfismo: llama a métodos comunes como encender() en objetos derivados
    - "Sobrecarga" simulada: buscar() con argumentos opcionales
    """

    def __init__(self):
        self.__dispositivos: List[DispositivoElectronico] = []  # Encapsulado

    def agregar(self, dispositivo: DispositivoElectronico) -> None:
        """Agrega un dispositivo al inventario."""
        self.__dispositivos.append(dispositivo)
        print(f"Agregado: {dispositivo.marca} {dispositivo.modelo}")

    def listar(self) -> List[DispositivoElectronico]:
        """Devuelve una copia de la lista para no exponer la interna."""
        return list(self.__dispositivos)  # Copia superficial

    def encender_todos(self) -> None:
        """Encender todos los dispositivos (polimorfismo en acción)."""
        print("\nEncendiendo todos los dispositivos:")
        for d in self.__dispositivos:
            print(f"  → {d.encender()}")

    def buscar(self, marca: str = None, modelo: str = None) -> List[DispositivoElectronico]:
        """
        Busca dispositivos por marca y/o modelo (simulación de sobrecarga con argumentos opcionales).
        """
        resultados = self.__dispositivos[:]
        if marca:
            resultados = [d for d in resultados if d.marca.lower() == marca.lower()]
        if modelo:
            resultados = [d for d in resultados if d.modelo.lower() == modelo.lower()]
        return resultados

    def contar_encendidos(self) -> int:
        """Cuenta cuántos dispositivos están encendidos."""
        return sum(1 for d in self.__dispositivos if d.esta_encendido())