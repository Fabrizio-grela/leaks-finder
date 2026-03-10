import os
import re
import argparse
import time  # <--- Paso 1: Importar la librería de tiempo
from colorama import Fore, Style, init
from patrones import PATRONES

init(autoreset=True)

def escanear(ruta, guardar_log=False):
    inicio = time.time()  # <--- Paso 2: Empezar el cronómetro aquí
    
    print(f"\n{Fore.CYAN}--- Buscador de Leaks iniciado en: {ruta} ---\n")
    encontrados = []

    for raiz, _, archivos in os.walk(ruta):
        # Filtros para que sea rápido y escalable
        if any(x in raiz for x in [".venv", ".git", "node_modules", "__pycache__"]):
            continue
            
        for nombre in archivos:
            if nombre.endswith(('.txt', '.env', '.conf', '.py', '.js', '.json', '.yml', '.yaml')):
                ruta_completa = os.path.join(raiz, nombre)
                resultados = revisar_archivo(ruta_completa)
                if resultados:
                    encontrados.extend(resultados)

    fin = time.time()  # <--- Paso 3: Frenar el cronómetro aquí (fuera del bucle)
    duracion = round(fin - inicio, 2)
    
    if guardar_log and encontrados:
        con_reporte(encontrados)

    # Paso 4: Mostrar el resultado final estilo Nmap
    print(f"\n{Fore.CYAN}--- Escaneo finalizado en {duracion} segundos ---")
    if encontrados:
        print(f"{Fore.RED}[!] Se encontraron {len(encontrados)} posibles leaks.")
    else:
        print(f"{Fore.GREEN}[+] No se detectaron leaks.")

def revisar_archivo(ruta):
    leaks_en_archivo = []
    try:
        with open(ruta, 'r', errors='ignore') as f:
            for num, linea in enumerate(f, 1):
                for nombre, regex in PATRONES.items():
                    if re.search(regex, linea):
                        msg = f"[!] {nombre} DETECTADO en {ruta} (Línea {num})"
                        print(f"{Fore.RED}{msg}")
                        leaks_en_archivo.append(msg)
    except:
        pass
    return leaks_en_archivo

def con_reporte(lista_leaks):
    with open("reporte_leaks.log", "w") as f:
        f.write("--- REPORTE DE SEGURIDAD ---\n")
        for item in lista_leaks:
            f.write(f"{item}\n")
    print(f"\n{Fore.GREEN}[+] Reporte guardado en: reporte_leaks.log")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Herramienta para detectar leaks de credenciales locales.")
    parser.add_argument("directorio", help="Carpeta que querés escanear", nargs='?', default=".")
    parser.add_argument("-o", "--output", help="Guardar resultados en un archivo log", action="store_true")
    
    args = parser.parse_args()
    escanear(args.directorio, args.output)