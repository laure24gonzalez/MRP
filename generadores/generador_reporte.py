from typing import Dict, Any, List
from dataclasses import dataclass

@dataclass
class Reporte:
    contenido: str
    formato: str
    fecha_generacion: str

class GeneradorReporte:

    def generar_reporte(self, datos_procesados: List[Dict[str, Any]]) -> Reporte:

        lineas = [f"{d['id']}: {d['nombre']} - {d['valor']}" for d in datos_procesados]
        contenido = "\n".join(lineas)
        from datetime import datetime
        fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        return Reporte(
            contenido=contenido,
            formato="txt",
            fecha_generacion=fecha
        )