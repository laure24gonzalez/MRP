from pathlib import Path
from fuentes.fuente_datos import FuenteDatos
from procesadores.procesador_datos import ProcesadorDatos
from generadores.generador_reporte import GeneradorReporte
from almacenadores.guardador_reporte import GuardadorReporte
from gestores.gestor_reporte import GestorReporte

def main():

    fuente = FuenteDatos()
    procesador = ProcesadorDatos()
    generador = GeneradorReporte()
    guardador = GuardadorReporte()
    gestor = GestorReporte(fuente, procesador, generador, guardador)
    

    ruta_salida = Path("reportes") / "reporte.txt"
    ruta_salida.parent.mkdir(exist_ok=True)
    

    reporte = gestor.generar_reporte(ruta_salida)
    print(f"Reporte generado: {reporte}")

if __name__ == "__main__":
    main()