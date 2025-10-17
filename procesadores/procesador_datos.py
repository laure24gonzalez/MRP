from typing import Dict, Any, List

class ProcesadorDatos:

    def procesar_datos(self, datos: List[Dict[str, Any]]) -> List[Dict[str, Any]]:

        return [
            {**d, "valor": d["valor"] * 2} for d in datos
        ]