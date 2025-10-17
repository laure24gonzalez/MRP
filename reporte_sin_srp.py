from pathlib import Path
from typing import List, Dict, Any

class ReporteSinSRP:

    def __init__(self):
        self.datos: List[Dict[str, Any]] = []
        self.reporte: str = ""

    def obtener_datos(self):

        self.datos = [
            {"id": 1, "nombre": "Producto A", "valor": 100},
            {"id": 2, "nombre": "Producto B", "valor": 200},
            {"id": 3, "nombre": "Producto C", "valor": 300}
        ]

    def procesar_datos(self):

        self.datos = [
            {**d, "valor": d["valor"] * 2} for d in self.datos
        ]

    def generar_reporte(self):

        lineas = [f"{d['id']}: {d['nombre']} - {d['valor']}" for d in self.datos]
        self.reporte = "\n".join(lineas)

    def guardar_reporte(self, ruta: Path):

        ruta.parent.mkdir(exist_ok=True)
        ruta.write_text(self.reporte, encoding="utf-8")

    def ejecutar(self, ruta: Path):
        self.obtener_datos()
        self.procesar_datos()
        self.generar_reporte()
        self.guardar_reporte(ruta)
        print(f"Reporte generado y guardado en {ruta}")

if __name__ == "__main__":
    ruta = Path("reportes") / "reporte_sin_srp.txt"
    reporte = ReporteSinSRP()
    reporte.ejecutar(ruta)
