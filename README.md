# 🐾 Detector de Animales con OpenCV

Sistema completo de detección y clasificación de animales usando Python y OpenCV.

## 📋 Características

- ✅ Detección de animales en tiempo real desde cámara web
- ✅ Procesamiento de imágenes estáticas
- ✅ Procesamiento de archivos de video
- ✅ Clasificación de especies animales
- ✅ Procesamiento avanzado de imágenes
- ✅ Múltiples filtros y efectos
- ✅ Detección de movimiento
- ✅ Segmentación de objetos

## 🚀 Instalación

### Requisitos Previos

- Python 3.7 o superior
- pip (gestor de paquetes de Python)

### Instalación de Dependencias

```bash
# Instalar todas las dependencias
pip3 install -r requirements.txt
```

Las dependencias incluyen:
- opencv-python (4.8.1.78)
- opencv-contrib-python (4.8.1.78)
- numpy (1.24.3)
- requests (2.31.0)
- pillow (10.0.0)

## 📖 Uso

### 1. Detector Principal de Animales

El módulo principal proporciona detección de animales en múltiples modos:

#### Modo Interactivo
```bash
python3 animal_detector.py
```

Luego selecciona una opción del menú:
1. Cámara web en tiempo real
2. Detectar en imagen
3. Detectar en video
4. Salir

#### Modo Línea de Comandos

**Detección desde cámara web:**
```bash
python3 animal_detector.py webcam
```

Controles durante la detección:
- `q`: Salir
- `s`: Capturar imagen
- `+`: Aumentar umbral de confianza
- `-`: Disminuir umbral de confianza

**Detección en imagen:**
```bash
python3 animal_detector.py image ruta/a/imagen.jpg
```

**Detección en video:**
```bash
python3 animal_detector.py video ruta/a/video.mp4
```

### 2. Clasificador de Animales

Clasifica especies animales detectadas:

```bash
python3 animal_classifier.py
```

Opciones:
1. Clasificar imagen
2. Ver base de datos de animales
3. Salir

**Animales soportados:**
- Perro
- Gato
- Pájaro
- Caballo
- Vaca
- Oveja
- Elefante
- León
- Tigre
- Oso

### 3. Procesador de Imágenes

Proporciona procesamiento avanzado de imágenes:

```bash
python3 image_processor.py
```

Este comando ejecuta una demostración que genera:
- Imágenes con diferentes filtros (blur, sharpen, edge, cartoon)
- Máscaras de detección
- Imágenes mejoradas

**Filtros disponibles:**
- `blur`: Desenfoque gaussiano
- `sharpen`: Afilado de imagen
- `edge`: Detección de bordes
- `cartoon`: Efecto de dibujo animado

### 4. Utilidades

Módulo de funciones auxiliares:

```bash
python3 utils.py
```

Muestra información del sistema y verifica la instalación.

## 📁 Estructura del Proyecto

```
.
├── animal_detector.py      # Detector principal de animales
├── animal_classifier.py    # Clasificador de especies
├── image_processor.py      # Procesamiento avanzado de imágenes
├── utils.py               # Funciones auxiliares
├── requirements.txt       # Dependencias del proyecto
├── README.md             # Este archivo
└── output/               # Directorio para resultados (se crea automáticamente)
```

## 🎯 Ejemplos de Uso

### Ejemplo 1: Detección en Tiempo Real

```bash
python3 animal_detector.py webcam
```

Esto abrirá tu cámara web y comenzará a detectar objetos en movimiento en tiempo real.

### Ejemplo 2: Procesar una Imagen

```bash
# Primero, coloca tu imagen en el directorio
python3 animal_detector.py image mi_foto.jpg

# El resultado se guardará como detected_mi_foto.jpg
```

### Ejemplo 3: Clasificar Animales

```bash
python3 animal_classifier.py
# Selecciona opción 1
# Ingresa la ruta de tu imagen
# El resultado se guardará como classified_[nombre].jpg
```

### Ejemplo 4: Aplicar Filtros

```python
from image_processor import ImageProcessor
import cv2

processor = ImageProcessor()
image = cv2.imread('mi_imagen.jpg')

# Aplicar efecto cartoon
cartoon = processor.apply_filters(image, 'cartoon')
cv2.imwrite('resultado_cartoon.jpg', cartoon)

# Mejorar imagen
enhanced = processor.enhance_image(image)
cv2.imwrite('resultado_mejorado.jpg', enhanced)
```

## 🔧 Configuración Avanzada

### Ajustar Umbral de Confianza

En `animal_detector.py`, puedes modificar:

```python
self.confidence_threshold = 0.5  # Valor entre 0.0 y 1.0
```

### Ajustar Detección de Movimiento

En `image_processor.py`, puedes modificar los parámetros de detección:

```python
# Umbral de área mínima para detección
if area > 1000:  # Cambiar este valor
    # Procesar detección
```

## 🐛 Solución de Problemas

### Error: "No se puede acceder a la cámara web"

En entornos sandbox o servidores sin cámara física:
- Usa el modo de imagen o video en su lugar
- Verifica permisos de acceso a la cámara

### Error: "No se encuentra la imagen"

- Verifica que la ruta sea correcta
- Usa rutas absolutas o relativas correctamente
- Formatos soportados: JPG, JPEG, PNG, BMP, TIFF, WEBP

### Bajo Rendimiento

- Reduce la resolución de entrada
- Aumenta el intervalo de procesamiento de frames
- Cierra otras aplicaciones que usen la cámara

## 📊 Características Técnicas

### Algoritmos Implementados

1. **Detección de Contornos**: Usando Canny edge detection
2. **Detección de Movimiento**: Diferencia de frames
3. **Segmentación por Color**: Usando espacio HSV
4. **Clasificación por Forma**: Análisis de características geométricas
5. **Mejora de Imagen**: CLAHE (Contrast Limited Adaptive Histogram Equalization)
6. **Filtros Morfológicos**: Apertura, cierre, dilatación, erosión

### Métricas de Rendimiento

- Procesamiento en tiempo real: ~15-30 FPS (dependiendo del hardware)
- Precisión de detección: Variable según condiciones de iluminación
- Latencia: < 100ms por frame

## 🎓 Conceptos de OpenCV Utilizados

- **Espacios de Color**: BGR, HSV, LAB, Escala de Grises
- **Operaciones Morfológicas**: Dilatación, Erosión, Apertura, Cierre
- **Detección de Bordes**: Canny, Sobel
- **Contornos**: Detección y análisis
- **Histogramas**: Análisis de distribución de color
- **Transformaciones**: Redimensionamiento, rotación
- **Filtros**: Gaussiano, Bilateral, Mediana

## 📚 Recursos Adicionales

### Documentación Oficial
- [OpenCV Documentation](https://docs.opencv.org/)
- [NumPy Documentation](https://numpy.org/doc/)

### Tutoriales Recomendados
- OpenCV Python Tutorials
- Computer Vision con Python
- Procesamiento de Imágenes Digitales

## 🤝 Contribuciones

Este es un proyecto educativo. Siéntete libre de:
- Agregar nuevas especies a la base de datos
- Implementar nuevos algoritmos de detección
- Mejorar la precisión de clasificación
- Optimizar el rendimiento

## 📝 Notas Importantes

1. **Cámara Web**: En entornos sandbox, la cámara web puede no estar disponible. Usa imágenes o videos en su lugar.

2. **Rendimiento**: El rendimiento depende del hardware. En sistemas con GPU, considera usar `cv2.cuda` para aceleración.

3. **Precisión**: Este sistema usa detección básica de contornos y color. Para mayor precisión, considera usar modelos de deep learning como YOLO o SSD.

4. **Formatos de Video**: Los formatos soportados dependen de los codecs instalados en tu sistema.

## 🔮 Mejoras Futuras

- [ ] Integración con modelos YOLO pre-entrenados
- [ ] Soporte para detección de múltiples animales simultáneos
- [ ] Interfaz gráfica (GUI) con Tkinter o PyQt
- [ ] Base de datos SQLite para almacenar detecciones
- [ ] API REST para detección remota
- [ ] Soporte para streaming de video en tiempo real
- [ ] Entrenamiento de modelos personalizados

## 📄 Licencia

Este proyecto es de código abierto y está disponible para fines educativos.

## 👨‍💻 Autor

Desarrollado con Python y OpenCV para demostración de técnicas de visión por computadora.

---

**¡Disfruta detectando animales con OpenCV! 🐶🐱🐦🐴**
