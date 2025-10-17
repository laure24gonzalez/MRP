from typing import Dict, Any, List

class FuenteDatos:

    def obtener_datos(self) -> List[Dict[str, Any]]:

        return [
            {"id": 1, "nombre": "Producto A", "valor": 100},
            {"id": 2, "nombre": "Producto B", "valor": 200},
            {"id": 3, "nombre": "Producto C", "valor": 300}
        ]