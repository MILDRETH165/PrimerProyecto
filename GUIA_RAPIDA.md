# 🚀 Guía Rápida - Detector de Animales con OpenCV

## ⚡ Inicio Rápido

### 1. Ejecutar Tutorial Básico (Recomendado para Principiantes)

```bash
python3 ejemplo_basico.py
```

Este comando genera 10 imágenes de ejemplo mostrando diferentes técnicas de OpenCV.

### 2. Detector Principal

```bash
# Modo interactivo
python3 animal_detector.py

# Detección desde webcam
python3 animal_detector.py webcam

# Procesar una imagen
python3 animal_detector.py image mi_imagen.jpg

# Procesar un video
python3 animal_detector.py video mi_video.mp4
```

### 3. Clasificador de Animales

```bash
python3 animal_classifier.py
```

### 4. Demo de Procesamiento de Imágenes

```bash
python3 image_processor.py
```

## 📦 Archivos del Proyecto

| Archivo | Descripción |
|---------|-------------|
| `animal_detector.py` | Detector principal con soporte para webcam, imágenes y videos |
| `animal_classifier.py` | Clasificador de especies animales |
| `image_processor.py` | Procesamiento avanzado de imágenes |
| `utils.py` | Funciones auxiliares y utilidades |
| `ejemplo_basico.py` | Tutorial paso a paso para principiantes |
| `requirements.txt` | Dependencias del proyecto |
| `README.md` | Documentación completa |

## 🎯 Casos de Uso Comunes

### Caso 1: Aprender OpenCV desde Cero

```bash
# Ejecuta el tutorial básico
python3 ejemplo_basico.py

# Revisa las imágenes generadas
ls ejemplo_*.jpg
```

### Caso 2: Detectar Animales en Fotos

```bash
# Coloca tu foto en el directorio
# Luego ejecuta:
python3 animal_detector.py image tu_foto.jpg

# El resultado se guarda como: detected_tu_foto.jpg
```

### Caso 3: Clasificar Especies

```bash
python3 animal_classifier.py
# Selecciona opción 1
# Ingresa la ruta de tu imagen
```

### Caso 4: Aplicar Filtros a Imágenes

```bash
# Ejecuta la demo
python3 image_processor.py

# Revisa los filtros generados
ls test_*.jpg
```

## 🔧 Comandos Útiles

```bash
# Ver información del sistema
python3 utils.py

# Verificar instalación de OpenCV
python3 -c "import cv2; print('OpenCV:', cv2.__version__)"

# Listar archivos generados
ls -lh *.jpg

# Crear directorio para tus imágenes
mkdir mis_imagenes
```

## 💡 Tips y Trucos

### Ajustar Sensibilidad de Detección

Durante la detección en tiempo real, usa:
- `+` para aumentar el umbral (menos detecciones, más precisas)
- `-` para disminuir el umbral (más detecciones, menos precisas)

### Capturar Imágenes

Durante la detección en tiempo real:
- Presiona `s` para guardar la imagen actual
- Las capturas se guardan como `captura_[número].jpg`

### Salir de la Aplicación

- Presiona `q` para salir de cualquier modo de detección

## 📊 Animales Detectables

El clasificador reconoce estas especies:

- 🐕 Perro
- 🐈 Gato
- 🐦 Pájaro
- 🐴 Caballo
- 🐄 Vaca
- 🐑 Oveja
- 🐘 Elefante
- 🦁 León
- 🐯 Tigre
- 🐻 Oso

## 🎨 Filtros Disponibles

El procesador de imágenes incluye:

1. **Blur** - Desenfoque gaussiano
2. **Sharpen** - Afilado de imagen
3. **Edge** - Detección de bordes
4. **Cartoon** - Efecto de dibujo animado
5. **Enhanced** - Mejora de contraste y brillo

## 🐛 Solución Rápida de Problemas

### "No se puede acceder a la cámara"
→ Usa imágenes o videos en lugar de webcam

### "No se encuentra el archivo"
→ Verifica que la ruta sea correcta y el archivo exista

### "Error al importar cv2"
→ Reinstala: `pip3 install opencv-python`

### Bajo rendimiento
→ Reduce la resolución o procesa menos frames

## 📚 Recursos de Aprendizaje

### Conceptos Básicos
1. Ejecuta `ejemplo_basico.py` para ver ejemplos prácticos
2. Lee los comentarios en el código
3. Experimenta modificando los parámetros

### Documentación
- README.md - Documentación completa
- Comentarios en el código fuente
- [OpenCV Docs](https://docs.opencv.org/)

## 🎓 Ejercicios Propuestos

1. **Básico**: Modifica `ejemplo_basico.py` para crear diferentes formas de animales
2. **Intermedio**: Ajusta los umbrales de detección en `animal_detector.py`
3. **Avanzado**: Agrega nuevas especies a `animal_classifier.py`

## 📞 Ayuda

Si tienes problemas:
1. Verifica que OpenCV esté instalado: `python3 -c "import cv2"`
2. Revisa los mensajes de error en la consola
3. Consulta README.md para más detalles

---

**¡Comienza ahora con `python3 ejemplo_basico.py`!** 🚀
