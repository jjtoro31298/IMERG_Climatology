# ---------------------------------------------------------------------------
# EN: Builds the climatology of IMERG precipitation (mean and standard
#     deviation for each calendar day, 366 days) over a study region, for
#     accumulation windows of 1 day (no accumulation), 7, 15 and 30 days.
#     It reads the original IMERG NetCDF and a reference climatology file (only
#     to take its time coordinate) and writes one NetCDF per accumulation
#     window in data/output.
#
# ES: Construye la climatologia de precipitacion IMERG (media y desviacion
#     estandar para cada dia del calendario, 366 dias) en una region de
#     estudio, para ventanas de acumulacion de 1 dia (sin acumulacion), 7, 15
#     y 30 dias. Lee el NetCDF original de IMERG y un archivo de climatologia
#     de referencia (solo para tomar su coordenada de tiempo) y escribe un
#     NetCDF por ventana de acumulacion en data/output.
# ---------------------------------------------------------------------------

import os

import numpy as np
import pandas as pd
import xarray as xr


# Project directories (relative to the repository root)
input_dir = "data/input"
reference_dir = "data/reference"
output_dir = "data/output"

# Input files
imerg_file = os.path.join(input_dir, "IMERG_original_2000_2024_V7.nc")
reference_climatology_file = os.path.join(
    reference_dir, "Climatologia_15D_IMERG.nc"
)

# Load reference climatology to obtain the time coordinate
with xr.open_dataset(reference_climatology_file) as ds_cl_reference:
    time_cl = ds_cl_reference.indexes["time"]

# Load original IMERG data
with xr.open_dataset(imerg_file) as ds:
    lat = ds.lat.data
    lon = ds.lon.data
    tiempo_imerg = ds.indexes["time"]
    data_imerg_original = np.array(ds["precipitation"])

# Select the study region
lista_lats_lons = [-8.05, 17.96, -89.95, -57.95]
lat_min, lat_max, lon_min, lon_max = lista_lats_lons

pos_lats = (lat >= lat_min) & (lat <= lat_max)
pos_lons = (lon >= lon_min) & (lon <= lon_max)

lat = lat[pos_lats]
lon = lon[pos_lons]
data_imerg = data_imerg_original[:, pos_lats, :][:, :, pos_lons]

# Reshape precipitation data into a DataFrame
var2d = data_imerg.reshape(
    data_imerg.shape[0],
    data_imerg.shape[1] * data_imerg.shape[2]
)
df_imerg = pd.DataFrame(data=var2d, index=tiempo_imerg)

# Define dates and accumulation periods
fechas_tmp = pd.date_range("2000-01-01", "2000-12-31")
fechas_str = np.array([fecha.strftime("%m-%d") for fecha in fechas_tmp])

acumulados = [0, 7, 15, 30]

# Generate climatology files
os.makedirs(output_dir, exist_ok=True)

for dias_acumulado in acumulados[:]:
    print(dias_acumulado)

    # Accumulate precipitation
    if dias_acumulado != 0:
        df_ppt_acum = df_imerg.rolling(
            window=dias_acumulado,
            min_periods=dias_acumulado
        ).sum()[dias_acumulado:]
    else:
        df_ppt_acum = df_imerg
        dias_acumulado = ""

    # Calculate climatological mean and standard deviation
    media = df_ppt_acum.groupby(
        [df_ppt_acum.index.month, df_ppt_acum.index.day]
    ).mean().values
    media_cl = media.reshape(media.shape[0], len(lat), len(lon))

    std = df_ppt_acum.groupby(
        [df_ppt_acum.index.month, df_ppt_acum.index.day]
    ).std().values
    std_cl = std.reshape(std.shape[0], len(lat), len(lon))

    ds_cl = xr.Dataset(
        data_vars={
            "media": (("time", "lat", "lon"), media_cl),
            "std": (("time", "lat", "lon"), std_cl),
            "fecha": (("time",), fechas_str),
        },
        coords={
            "time": time_cl,
            "lat": lat,
            "lon": lon,
        },
    )

    name_file = f"Climatologia_{dias_acumulado}D_IMERG.nc"
    output_file = os.path.join(output_dir, name_file)
    ds_cl.to_netcdf(output_file)
    ds_cl.close()
