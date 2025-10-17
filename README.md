# Sistema de Generación de Reportes (SRP)

Este proyecto implementa un sistema modular para la generación de reportes siguiendo el Principio de Responsabilidad Única (Single Responsibility Principle - SRP).

## Estructura del Proyecto

```
SRP_Reporte/
│
├── main.py                     # Punto de entrada principal
│
├── fuentes/                    # Módulo para obtención de datos
│   └── fuente_datos.py
│
├── procesadores/               # Módulo para procesamiento de datos
│   └── procesador_datos.py
│
├── generadores/               # Módulo para generación de reportes
│   └── generador_reporte.py
│
├── almacenadores/             # Módulo para almacenamiento de reportes
│   └── guardador_reporte.py
│
└── gestores/                  # Módulo para gestión del proceso
    └── gestor_reporte.py
```

## Requisitos

- Python 3.8 o superior
- No se requieren dependencias externas adicionales

## Instalación

1. Clonar el repositorio:
```bash
git clone <url-del-repositorio>
cd SRP_Reporte
```

2. (Opcional) Crear y activar un entorno virtual:
```bash
python -m venv venv
# En Windows:
venv\Scripts\activate
# En Unix o MacOS:
source venv/bin/activate
```

## Uso

1. Ejecutar el programa principal:
```bash
python main.py
```

El programa creará una carpeta `reportes` y generará un archivo `reporte.txt` dentro de ella.

## Personalización

Para adaptar el sistema a tus necesidades, debes implementar la lógica específica en cada uno de los siguientes componentes:

### 1. FuenteDatos
Implementa el método `obtener_datos()` en `fuentes/fuente_datos.py` para obtener datos de tu fuente específica (base de datos, API, archivo, etc.).

### 2. ProcesadorDatos
Implementa el método `procesar_datos()` en `procesadores/procesador_datos.py` para transformar los datos según tus necesidades.

### 3. GeneradorReporte
Implementa el método `generar_reporte()` en `generadores/generador_reporte.py` para crear el formato de reporte deseado.

### 4. GuardadorReporte
Implementa el método `guardar_reporte()` en `almacenadores/guardador_reporte.py` para guardar el reporte en el formato y ubicación deseados.

## Ejemplo de Implementación

```python
# En fuente_datos.py
def obtener_datos(self) -> List[Dict[str, Any]]:
    return [{"id": 1, "nombre": "Ejemplo", "valor": 100}]

# En procesador_datos.py
def procesar_datos(self, datos: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    return [{"id": d["id"], "nombre": d["nombre"].upper(), "valor": d["valor"] * 2} 
            for d in datos]

# En generador_reporte.py
def generar_reporte(self, datos_procesados: List[Dict[str, Any]]) -> Reporte:
    contenido = "\n".join([f"{d['nombre']}: {d['valor']}" for d in datos_procesados])
    return Reporte(contenido=contenido, formato="txt", 
                  fecha_generacion=datetime.now().strftime("%Y-%m-%d"))

# En guardador_reporte.py
def guardar_reporte(self, reporte: Reporte, ruta_destino: Path) -> bool:
    try:
        ruta_destino.write_text(reporte.contenido)
        return True
    except Exception:
        return False
```

## Principios de Diseño

El proyecto sigue el Principio de Responsabilidad Única (SRP), donde cada clase tiene una única razón para cambiar:

- `FuenteDatos`: Responsable solo de la obtención de datos
- `ProcesadorDatos`: Responsable solo del procesamiento de datos
- `GeneradorReporte`: Responsable solo de la generación del reporte
- `GuardadorReporte`: Responsable solo del almacenamiento del reporte
- `GestorReporte`: Responsable de coordinar el proceso completo

## Contribución

1. Fork el proyecto
2. Crea tu rama de características (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request