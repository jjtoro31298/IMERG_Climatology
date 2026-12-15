# IMERG Precipitation Climatology | Climatología de precipitación IMERG

**Author / Autor:** Juan José Toro  
**Contact:** [juantoro31296@gmail.com](mailto:juantoro31296@gmail.com)

---

## English

### Overview
This project calculates daily precipitation climatologies from an IMERG NetCDF dataset. It optionally accumulates precipitation over 7-, 15-, and 30-day windows, then calculates the climatological mean and standard deviation for each calendar day.

### Workflow
1. Load the original IMERG precipitation dataset.
2. Load a reference climatology NetCDF file to obtain the output time coordinate.
3. Subset the data to the geographic extent defined in the script.
4. Reshape the gridded time series into a Pandas DataFrame.
5. Calculate precipitation totals for the configured accumulation windows (0, 7, 15, and 30 days).
6. Group values by month and day and calculate the mean and standard deviation.
7. Save one NetCDF file for each accumulation period.

### Repository structure
```text
01_IMERG_Climatology/
├── README.md
├── requirements.txt
├── 9_CL_IMERG_Clean.py
└── data/
    ├── input/       # Original IMERG NetCDF file
    ├── reference/   # Reference climatology NetCDF file
    └── output/      # Generated climatology NetCDF files
```

### Input data
Place the following files in the corresponding directories:

- `data/input/IMERG_original_2000_2024_V7.nc`
- `data/reference/Climatologia_15D_IMERG.nc`

The input dataset must contain `precipitation` and the coordinates `lat`, `lon`, and `time`. The reference file must contain a `time` coordinate.

### Output
The script writes NetCDF files to `data/output/`, with filenames following this pattern:

- `Climatologia_D_IMERG.nc` (no accumulation)
- `Climatologia_7D_IMERG.nc`
- `Climatologia_15D_IMERG.nc`
- `Climatologia_30D_IMERG.nc`

Each output contains:
- `media`: daily climatological mean precipitation.
- `std`: daily climatological standard deviation.
- `fecha`: calendar date represented as `MM-DD`.

### Installation and execution
Use Python 3. Install the dependencies:

```bash
pip install -r requirements.txt
```

Run the script from the project root:

```bash
python 9_CL_IMERG_Clean.py
```

### Configuration
The geographic extent and accumulation periods are defined near the beginning of the script. Adjust them to match the study area and analysis requirements.

### Notes
- The script expects the input files to use the filenames listed above.
- The reference file supplies the output `time` coordinate; it is not used to calculate the precipitation statistics.
- Check that the reference time coordinate has the same length as the number of calendar-day groups produced from the input data. Leap days can affect this length.
- The script was cleaned for publication by replacing machine-specific paths with project-relative paths. The original calculation workflow was retained.

---

## Español

### Descripción general
Este proyecto calcula climatologías diarias de precipitación a partir de un conjunto de datos IMERG en formato NetCDF. También permite acumular la precipitación en ventanas de 7, 15 y 30 días, para posteriormente calcular la media climatológica y la desviación estándar de cada día calendario.

### Flujo de trabajo
1. Cargar el conjunto de datos original de precipitación IMERG.
2. Cargar un archivo NetCDF de climatología de referencia para obtener la coordenada temporal de salida.
3. Recortar los datos según la extensión geográfica definida en el script.
4. Transformar la serie temporal de datos espaciales en un DataFrame de Pandas.
5. Calcular los acumulados de precipitación para las ventanas configuradas (0, 7, 15 y 30 días).
6. Agrupar los valores por mes y día, y calcular la media y la desviación estándar.
7. Guardar un archivo NetCDF para cada periodo de acumulación.

### Estructura del repositorio
```text
01_IMERG_Climatology/
├── README.md
├── requirements.txt
├── 9_CL_IMERG_Clean.py
└── data/
    ├── input/       # Archivo NetCDF original de IMERG
    ├── reference/   # NetCDF de climatología de referencia
    └── output/      # Archivos NetCDF generados
```

### Datos de entrada
Ubica los siguientes archivos en las carpetas correspondientes:

- `data/input/IMERG_original_2000_2024_V7.nc`
- `data/reference/Climatologia_15D_IMERG.nc`

El conjunto de datos de entrada debe contener la variable `precipitation` y las coordenadas `lat`, `lon` y `time`. El archivo de referencia debe contener una coordenada `time`.

### Resultados
El script guarda los archivos NetCDF en `data/output/`, con nombres siguiendo este patrón:

- `Climatologia_D_IMERG.nc` (sin acumulación)
- `Climatologia_7D_IMERG.nc`
- `Climatologia_15D_IMERG.nc`
- `Climatologia_30D_IMERG.nc`

Cada archivo contiene:
- `media`: media climatológica diaria de precipitación.
- `std`: desviación estándar climatológica diaria.
- `fecha`: fecha calendario representada como `MM-DD`.

### Instalación y ejecución
Se requiere Python 3. Instala las dependencias con:

```bash
pip install -r requirements.txt
```

Ejecuta el script desde la carpeta raíz del proyecto:

```bash
python 9_CL_IMERG_Clean.py
```

### Configuración
La extensión geográfica y los periodos de acumulación se definen al inicio del script. Puedes modificarlos según el área de estudio y los requerimientos del análisis.

### Consideraciones
- El script espera que los archivos de entrada tengan los nombres indicados anteriormente.
- El archivo de referencia proporciona la coordenada `time` de los archivos de salida; no se utiliza para calcular las estadísticas de precipitación.
- Verifica que la longitud de la coordenada temporal de referencia coincida con el número de grupos diarios obtenidos de los datos. Los años bisiestos pueden afectar esta longitud.
- El código fue depurado para su publicación, reemplazando rutas específicas de equipos por rutas relativas al proyecto. Se conservó el flujo de cálculo original.
