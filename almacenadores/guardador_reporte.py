from pathlib import Path
from generadores.generador_reporte import Reporte

class GuardadorReporte:

    def guardar_reporte(self, reporte: Reporte, ruta_destino: Path) -> bool:

        try:
            ruta_destino.write_text(reporte.contenido, encoding="utf-8")
            return True
        except Exception as e:
            print(f"Error al guardar el reporte: {e}")
            return False