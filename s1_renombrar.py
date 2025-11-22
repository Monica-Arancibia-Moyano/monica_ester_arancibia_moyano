import os

# Asigna nombre y apellido 
nombre = "semana"
apellido = "tres"

# Carpeta donde se encuentran los archivos .log
carpeta = '.'

# Valor incremental p/ archivos
contador = 1

for archivo in os.listdir(carpeta):
    if archivo.endswith(".log"):
        nuevo_nombre = f"{nombre}_{apellido}_{contador}.log"
        ruta_vieja = os.path.join(carpeta, archivo)
        ruta_nueva = os.path.join(carpeta, nuevo_nombre)

        # Renombra el archivo
        os.rename(ruta_vieja, ruta_nueva)
        print(f"Archivo renombrado: {archivo} → {nuevo_nombre}")

        # Aumentamos el contador
        contador += 1

print("\n Proceso completado correctamente.")
