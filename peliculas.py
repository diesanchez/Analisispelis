import pandas as pd
import matplotlib.pyplot as plt

# leer el archivo CSV
df = pd.read_csv("peliculas.csv")

print("DATOS ORIGINALES")
print(df)

# nuevo DataFrame con las columnas necesarias
peliculas = df[["titulo", "genero", "calificacion"]].copy()

#columna clasica
peliculas["clasica"] = df["anio"] < 1995

# funcion para clasificar las peliculas
def clasificar(calificacion):
    
    if calificacion > 8.5:
        return "Excelente"
    
    elif calificacion >= 7.0:
        return "Buena"
    
    elif calificacion >= 5.0:
        return "Regular"

    elif calificacion >= 3.0:
        return "Mala"

    else:
        return "Pesima"
    
# Crear la columna Apreciacion
peliculas["Apreciacion"] = peliculas["calificacion"].apply(clasificar)

# exportar el nuevo DataFrame
peliculas.to_csv("output/peliculasProcesadas.csv", index=False)

print("\nPELICULAS PROCESADAS")
print(peliculas)


# promedio de calificacion por genero
promedio_genero = df.groupby("genero")["calificacion"].mean()

print("\nPROMEDIO DE CALIFICACION POR GENERO")
print(promedio_genero)


# grafica de promedio por genero
promedio_genero.plot(kind="bar")

plt.title("Promedio de calificacion por genero")
plt.xlabel("Genero")
plt.ylabel("Promedio de calificacion")
plt.tight_layout()

plt.savefig("output/generosCalificaciones.png")
plt.show()
plt.close()


# calcular la cantidad de peliculas por genero
cantidad_genero = df.groupby("genero").size()

print("\nCANTIDAD DE PELICULAS POR GENERO")
print(cantidad_genero)


# grafica de cantidad por genero
cantidad_genero.plot(kind="bar")

plt.title("Cantidad de peliculas por genero")
plt.xlabel("Genero")
plt.ylabel("Cantidad de peliculas")
plt.tight_layout()

plt.savefig("output/generosCantidad.png")
plt.show()
plt.close()


print("\nAnalisis terminado correctamente.")
