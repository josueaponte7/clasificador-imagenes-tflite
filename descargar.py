# Descarga imágenes de iNaturalist por especie, a las carpetas del dataset.
# Solo baja observaciones "research-grade" (especie confirmada por varios humanos).

import os
import time
import requests
from pyinaturalist import get_observations

# Cada entrada: nombre científico -> carpeta destino dentro de dataset/
ESPECIES = {
    "Columba livia":       "paloma",
    "Musca domestica":     "mosca",
    "Periplaneta americana": "cucaracha",
    "Citrus reticulata":   "mandarina",
}

FOTOS_POR_ESPECIE = 150   # cuántas intentar bajar por categoría
CARPETA_BASE = "dataset"  # ya existe, con las subcarpetas dentro

def descargar_especie(nombre_cientifico, carpeta):
    destino = os.path.join(CARPETA_BASE, carpeta)
    os.makedirs(destino, exist_ok=True)
    print(f"\n--- {nombre_cientifico} -> {carpeta}/ ---")

    descargadas = 0
    pagina = 1

    while descargadas < FOTOS_POR_ESPECIE:
        # Pedimos una página de observaciones confirmadas de esta especie.
        respuesta = get_observations(
            taxon_name=nombre_cientifico,
            quality_grade="research",
            photos=True,
            per_page=50,
            page=pagina,
        )
        resultados = respuesta["results"]
        if not resultados:
            break  # no hay más observaciones

        for obs in resultados:
            if descargadas >= FOTOS_POR_ESPECIE:
                break
            for foto in obs.get("photos", []):
                if descargadas >= FOTOS_POR_ESPECIE:
                    break
                url = foto["url"].replace("square", "medium")
                try:
                    img = requests.get(url, timeout=20)
                    if img.status_code == 200:
                        ruta = os.path.join(destino, f"{carpeta}_{descargadas}.jpg")
                        with open(ruta, "wb") as f:
                            f.write(img.content)
                        descargadas += 1
                        print(f"  {descargadas}/{FOTOS_POR_ESPECIE}", end="\r")
                except Exception:
                    pass  # si una foto falla, seguimos con la siguiente
                time.sleep(0.5)  # pausa para no saturar el servidor

        pagina += 1

    print(f"\n  Listo: {descargadas} imágenes en {carpeta}/")

if __name__ == "__main__":
    for nombre, carpeta in ESPECIES.items():
        descargar_especie(nombre, carpeta)
    print("\nDescarga completa.")