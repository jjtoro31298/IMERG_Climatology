# IMERG Daily Climatology
**Mean and standard deviation of precipitation for each calendar day and several accumulation windows (Python)**
**Media y desviación estándar de la precipitación para cada día del calendario y varias ventanas de acumulación (Python)**

---

## 🇬🇧 English

### Overview
A climatology describes the "usual" precipitation for each day of the year, and it is the reference against which anomalies and forecast skill are normally measured. This script builds it from the IMERG satellite precipitation record: for every grid cell of a study region it computes the mean and the standard deviation of the precipitation of each calendar day, for daily values and for accumulated precipitation over 7, 15 and 30 days.

### How it works
1. The time coordinate of a reference climatology file is read (`Climatologia_15D_IMERG.nc`); it provides the 366 calendar days that the outputs use.
2. The original IMERG file is read and cropped to the study region (latitude −8.05 to 17.96, longitude −89.95 to −57.95).
3. The data are reshaped into a table (time × grid points).
4. For each accumulation window (`acumulados = [0, 7, 15, 30]`; 0 means no accumulation) the precipitation is accumulated with a rolling sum over the preceding days.
5. The values are grouped by month and day, and the mean and the standard deviation are computed for each of the 366 calendar days.
6. The results are reshaped back to (time, lat, lon) and saved as one NetCDF file per window.

### Repository structure
```
├── src/
│   └── 9_CL_IMERG_Clean.py
├── data/                     # not included (see "Data availability")
│   ├── input/                # IMERG_original_2000_2024_V7.nc
│   ├── reference/            # Climatologia_15D_IMERG.nc
│   └── output/               # generated climatologies
├── requirements.txt
├── .gitignore
└── README.md
```

### Requirements and usage
- Python 3 with the packages in `requirements.txt`.
- Place the input files in `data/input/` (variable `precipitation`, dimensions time, lat, lon) and `data/reference/` as shown above. The paths are relative to the repository root.
- Run from the repository root: `python src/9_CL_IMERG_Clean.py`
- The study region is set in `lista_lats_lons` and the accumulation windows in `acumulados`.

### Output
In `data/output/`, one file per window, each with the variables `media`, `std` (dimensions time, lat, lon) and `fecha` (month-day label of each time step):
`Climatologia_D_IMERG.nc` (no accumulation), `Climatologia_7D_IMERG.nc`, `Climatologia_15D_IMERG.nc` and `Climatologia_30D_IMERG.nc`.

### Data availability
The NetCDF files are **not included** because of their size. IMERG precipitation is distributed by NASA; the expected inputs are described above.

### Notes
- Author: **Juan José Toro Yepes** · juantoro31296@gmail.com

---

## 🇪🇸 Español

### Descripción general
Una climatología describe la precipitación "habitual" de cada día del año y es la referencia con la que normalmente se miden las anomalías y la habilidad de un pronóstico. Este script la construye a partir del registro satelital de precipitación IMERG: para cada celda de una región de estudio calcula la media y la desviación estándar de la precipitación de cada día del calendario, tanto para valores diarios como para la precipitación acumulada en 7, 15 y 30 días.

### Cómo funciona
1. Se lee la coordenada de tiempo de un archivo de climatología de referencia (`Climatologia_15D_IMERG.nc`), que aporta los 366 días del calendario que usan los resultados.
2. Se lee el archivo original de IMERG y se recorta a la región de estudio (latitud −8.05 a 17.96, longitud −89.95 a −57.95).
3. Los datos se reorganizan en una tabla (tiempo × puntos de malla).
4. Para cada ventana de acumulación (`acumulados = [0, 7, 15, 30]`; 0 significa sin acumulación) la precipitación se acumula con una suma móvil sobre los días anteriores.
5. Los valores se agrupan por mes y día, y se calculan la media y la desviación estándar para cada uno de los 366 días del calendario.
6. Los resultados se reorganizan a (tiempo, lat, lon) y se guardan en un archivo NetCDF por ventana.

### Estructura del repositorio
```
├── src/
│   └── 9_CL_IMERG_Clean.py
├── data/                     # no se incluye (ver "Disponibilidad de datos")
│   ├── input/                # IMERG_original_2000_2024_V7.nc
│   ├── reference/            # Climatologia_15D_IMERG.nc
│   └── output/               # climatologías generadas
├── requirements.txt
├── .gitignore
└── README.md
```

### Requisitos y uso
- Python 3 con los paquetes de `requirements.txt`.
- Colocar los archivos de entrada en `data/input/` (variable `precipitation`, dimensiones tiempo, lat, lon) y `data/reference/` como se indica arriba. Las rutas son relativas a la raíz del repositorio.
- Ejecutar desde la raíz del repositorio: `python src/9_CL_IMERG_Clean.py`
- La región de estudio se define en `lista_lats_lons` y las ventanas de acumulación en `acumulados`.

### Resultados
En `data/output/`, un archivo por ventana, cada uno con las variables `media`, `std` (dimensiones tiempo, lat, lon) y `fecha` (etiqueta mes-día de cada paso de tiempo):
`Climatologia_D_IMERG.nc` (sin acumulación), `Climatologia_7D_IMERG.nc`, `Climatologia_15D_IMERG.nc` y `Climatologia_30D_IMERG.nc`.

### Disponibilidad de datos
Los archivos NetCDF **no se incluyen** por su tamaño. La precipitación IMERG es distribuida por la NASA; las entradas esperadas están descritas arriba.

### Notas
- Autor: **Juan José Toro Yepes** · juantoro31296@gmail.com
