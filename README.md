# Clasificador de imágenes on-device — 5 categorías

Clasificador de imágenes entrenado con **transfer learning** sobre MobileNetV2,
capaz de reconocer cinco categorías (paloma, mosca, cucaracha, aloe vera y
mandarina) y exportado a TensorFlow Lite para correr **offline en el teléfono**.

Proyecto de aprendizaje centrado en el flujo completo de un clasificador propio:
desde la obtención del dataset hasta un modelo `.tflite` listo para móvil.

## Qué demuestra

- Construcción de un dataset propio desde la API de iNaturalist
- Transfer learning sobre MobileNetV2 (reentrenando solo la capa final)
- Entrenamiento en Google Colab con GPU
- Exportación y cuantización a TensorFlow Lite para inferencia on-device

## Resultado

- **95% de precisión** sobre el conjunto de validación (141 imágenes no vistas)
- Modelo final de **2,4 MB**, apto para cualquier teléfono
- 5 categorías, ~150 imágenes por categoría

## Stack

- Python · TensorFlow / Keras
- MobileNetV2 (transfer learning)
- pyinaturalist (descarga del dataset)
- Google Colab (entrenamiento con GPU)
- TensorFlow Lite (formato de salida)

## Cómo reproducirlo

El dataset no se incluye en el repositorio (las imágenes pertenecen a sus
autores en iNaturalist). Para recrearlo:

1. Instalar dependencias: `pip install pyinaturalist requests`
2. Ejecutar `descargar.py` para descargar las imágenes por especie
3. Abrir `entrenar_clasificador_bichos.ipynb` en Google Colab
4. Subir el dataset, ejecutar las celdas en orden

## Archivos

- `descargar.py` — descarga imágenes de iNaturalist por especie
- `entrenar_clasificador_bichos.ipynb` — notebook de entrenamiento completo
- `modelo_bichos.tflite` — modelo entrenado, listo para usar
- `etiquetas.txt` — categorías en el orden que espera el modelo