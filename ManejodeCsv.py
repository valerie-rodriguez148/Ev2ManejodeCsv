# Importaciones de Librerías
from pathlib import Path
import argparse
import logging
import sys
import datetime
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Configuracion Basica
logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")

#Funcion Principal
def main():
    # Argunmentos Terminal 
    parser = argparse.ArgumentParser(description="Genera reporte desde archivo CSV")
    parser.add_argument("--csv", "-c", type=str, help="Ruta del archivo csv")
    args = parser.parse_args()

    # Verifica la existencia del archivo 
    csv_path = Path(args.csv) if args.csv else Path("Ev2ManejodeCsv\inventario.csv")

    print(f"\n Ruta actual: {Path.cwd()}")
    print(f" Buscando archivo: {csv_path.resolve()}")

    if not csv_path.exists():
        logging.error(f"No se encontró el archivo: {csv_path}")
        sys.exit(1)
    
    # Cargar el archivo csv
    dfarchivo = pd.read_csv(csv_path)
    logging.info("Archivo cargado correctamente")

    # Mostrar los primeros registros 
    print("\nPrimeros registros del archivo:")
    print(dfarchivo.head(), "\n")

    # Estadisticas con panda
    print("Estadisticas del archivo (con pandas):")
    print(dfarchivo.describe(include="all"), "\n")

    # Medidas de tendencia central 
    if "cantidad" in dfarchivo.columns:
        print("\n Estadisticas detalladas de columna cantidad:")
        print(f"Media: {dfarchivo['cantidad'].mean():.2f}")
        print(f"Mediana: {dfarchivo['cantidad'].median():.2f}")
        print(f"Moda: {dfarchivo['cantidad'].mode().values}")
        print(f"Varianza: {dfarchivo['cantidad'].var():.2f}")
        print(f"Desviación estándar: {dfarchivo['cantidad'].std():.2f}\n")
    
    # Manejo de libreria numpy con calumna cantidad 
    if "cantidad" in dfarchivo.columns:
        arr = dfarchivo["cantidad"].to_numpy() # conversion de columna en array 
        print("\n Estadisticas con NumPy de columna cantidad:")
        print(f"Suma: {np.sum(arr)}")
        print(f"Promedio: {np.mean(arr)}")
        print(f"Desviacion Estandar: {np.std(arr)}")
        print(f"Valor Maximo: {np.max(arr)}")
        print(f"Valor Minimo: {np.min(arr)}")

    # Generacion de grafico 
    if "total" in dfarchivo.columns:
        plt.figure(figsize=(10, 5))
        plt.bar(dfarchivo["nombre"], dfarchivo["total"], color="skyblue", edgecolor="black")
        plt.xticks(rotation=75, ha="right")
        plt.title("Totales de venta por producto")
        plt.xlabel("Producto")
        plt.ylabel("Total ($)")
        plt.tight_layout()

        # Guardar el gráfico
        plt.savefig("grafico_total.png")
        logging.info("Gráfico guardado como 'grafico_total.png'")
        plt.show()

# ejecutamos la funcion principal 
if __name__ == "__main__":
    main()    






