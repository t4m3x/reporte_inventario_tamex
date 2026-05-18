# Automatización del Valor de Inventario y Portal Web — TAMEX

Este proyecto automatiza la extracción, procesamiento y consolidación de datos logísticos y financieros de **TAMEX**. Centraliza la información distribuida en servidores de red, actualiza un reporte maestro en Excel con métricas e imágenes dinámicas, y genera de forma espejo un portal web local para la consulta rápida de KPIs e indicadores clave.

---

## 🚀 Funcionalidades Principales

- **Sincronización Multi-Origen:**  
  Busca y procesa diariamente archivos maestros de inventario, tránsitos, DOH, órdenes de compra pendientes y entradas de planeación desde rutas UNC (`\\192.168.1.195\odbc_dir\Planeacion`).

- **Cálculo Dinámico de KPIs:**  
  Evalúa importes monetarios en tiempo real considerando existencias, costos promedio y tipos de cambio, manejando de forma limpia valores nulos (`NULL`).

- **Segmentación y Análisis:**  
  Clasifica y actualiza pestañas clave en el archivo maestro de Excel:
  - Análisis General
  - ABC
  - Tránsitos
  - Días de Inventario
  - Históricos por Categoría/Almacén
  - Comportamiento

- **Análisis de Comportamiento:**  
  Mantiene un registro histórico diario (anteponiendo la fecha más reciente arriba) calculando variaciones diarias contra un objetivo constante.

- **Gráficas de Doble Eje:**  
  Genera visualizaciones automáticas de los últimos 7 días usando `matplotlib` para contrastar el **Valor Total** frente al **DOH Inmediato (Días)**.

- **Tablas Dinámicas de Proveedores (Top 10):**  
  Desglosa las Órdenes de Compra pendientes por proveedor y por proyecto, consolidando un Top 10 diario de entradas monetarias.

- **Despliegue en Portal Web:**  
  Traduce las métricas clave a una plantilla HTML basada en Bootstrap (`index.html`) e inserta una animación logística fluida, guardando los resultados listos para producción en la ruta de distribución.

---

## 📂 Estructura del Repositorio

| Archivo | Descripción |
|---|---|
| `valor_inventario.py` | Script principal que ejecuta el pipeline de datos, cálculos en Pandas y orquestación con OpenPyXL y Matplotlib. |
| `actualizar_portal.py` | Módulo auxiliar encargado de renderizar los datos procesados dentro de la plantilla web. |
| `index.html` | Plantilla base con diseño corporativo (azul/naranja TAMEX) y animaciones CSS para el visualizador del portal. |
| `requirements.txt` | Listado de librerías de Python requeridas para la portabilidad del sistema. |
| `.gitignore` | Filtro de seguridad que evita la subida de entornos virtuales (`venv`), datos sensibles de prueba (`.xlsx`) o gráficos en caché. |

---

## 🛠️ Requisitos e Instalación en una Nueva Computadora

### 1. Prerrequisitos de Red

La computadora donde se ejecute este script debe estar conectada a la red de la empresa y contar con credenciales de lectura/escritura vigentes para las siguientes rutas UNC:

- **Origen de Datos:**  
  `\\192.168.1.195\odbc_dir\Planeacion`

- **Destino y Producción:**  
  `\\192.168.11.1\Planeacion\PublicaInventario`

---

### 2. Clonar el Proyecto

```bash
git clone https://github.com/t4m3x/valor-inventario.git
cd valor-inventario
```

---

### 3. Entorno Virtual e Instalación de Dependencias

Se recomienda usar un entorno virtual limpio para evitar conflictos de librerías.

```bash
# Crear entorno virtual
python -m venv venv

# Activar entorno (Windows)
venv\Scripts\activate

# Instalar librerías del proyecto
pip install -r requirements.txt
```

---

## 🏃‍♂️ Ejecución del Reporte

Para correr el proceso de forma manual o automatizada mediante una tarea programada de Windows, ejecuta:

```bash
python valor_inventario.py
```

El script imprimirá en la consola:

- La bitácora de los archivos encontrados
- Las sumas de validación
- El estado de actualización del libro maestro de Excel
- La confirmación de publicación del portal web corporativo

---

## 📊 Tecnologías Utilizadas

- Python 3.x
- Pandas
- OpenPyXL
- Matplotlib
- Bootstrap 5
- HTML5 + CSS3
- Windows Task Scheduler

---

## 🔐 Consideraciones de Seguridad

El repositorio utiliza un archivo `.gitignore` para evitar la publicación accidental de:

- Entornos virtuales (`venv/`)
- Archivos temporales
- Reportes `.xlsx`
- Imágenes generadas automáticamente
- Cachés de Python (`__pycache__/`)

---

## 📌 Flujo General del Sistema

```text
Archivos UNC
      ↓
Lectura con Pandas
      ↓
Transformación y KPIs
      ↓
Actualización Excel Maestro
      ↓
Generación de Gráficas
      ↓
Actualización Portal HTML
      ↓
Publicación en Red Corporativa
```

---

## 🏢 Departamento Responsable

**Departamento de Planeación — TAMEX**
