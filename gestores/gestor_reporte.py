from pathlib import Path
from typing import Optional
from fuentes.fuente_datos import FuenteDatos
from procesadores.procesador_datos import ProcesadorDatos
from generadores.generador_reporte import GeneradorReporte, Reporte
from almacenadores.guardador_reporte import GuardadorReporte

class GestorReporte:

    def __init__(
        self,
        fuente_datos: FuenteDatos,
        procesador_datos: ProcesadorDatos,
        generador_reporte: GeneradorReporte,
        guardador_reporte: GuardadorReporte
    ):
        self.fuente_datos = fuente_datos
        self.procesador_datos = procesador_datos
        self.generador_reporte = generador_reporte
        self.guardador_reporte = guardador_reporte

    def generar_reporte(self, ruta_destino: Optional[Path] = None) -> Reporte:

        datos = self.fuente_datos.obtener_datos()
        

        datos_procesados = self.procesador_datos.procesar_datos(datos)
        

        reporte = self.generador_reporte.generar_reporte(datos_procesados)
        

        if ruta_destino:
            self.guardador_reporte.guardar_reporte(reporte, ruta_destino)
        
        return reporte