import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


df = pd.read_csv("peliculas.csv")


col_titulo = "titulo"
col_genero = "genero"
col_calificacion = "calificacion"
col_anio = "anio"


df_transformado = df[[col_titulo, col_genero, col_calificacion]].copy()


df_transformado["clasica"] = df[col_anio] < 1995


cal = df_transformado[col_calificacion]
condiciones = [
    cal > 8.5,
    (cal >= 7.0) & (cal <= 8.5),
    (cal >= 5.0) & (cal < 7.0),
    (cal >= 3.0) & (cal < 5.0),
    (cal >= 0.0) & (cal < 3.0),
]
etiquetas = ["Excelente", "Buena", "Regular", "Mala", "Pésima"]

df_transformado["Apreciación"] = np.select(condiciones, etiquetas, default="Sin clasificar")


df_transformado.to_csv("peliculas_transformadas.csv", index=False, encoding="utf-8")


promedio_por_genero = (
    df_transformado.groupby(col_genero)[col_calificacion]
    .mean()
    .sort_values(ascending=False)
)

cantidad_por_genero = (
    df_transformado.groupby(col_genero)[col_titulo]
    .count()
    .sort_values(ascending=False)
)


plt.figure(figsize=(10, 6))
promedio_por_genero.plot(kind="bar")
plt.title("Promedio de calificación por género")
plt.xlabel("Género")
plt.ylabel("Promedio de calificación")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig("generosCalificaciones.png", dpi=300)
plt.close()


plt.figure(figsize=(10, 6))
cantidad_por_genero.plot(kind="bar")
plt.title("Cantidad de películas por género")
plt.xlabel("Género")
plt.ylabel("Cantidad de películas")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig("generosCantidad.png", dpi=300)
plt.close()

print("Proceso completado correctamente.")