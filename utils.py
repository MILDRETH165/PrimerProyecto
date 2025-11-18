#!/usr/bin/env python3
"""
Utilidades para el sistema de detección de animales
"""

import cv2
import numpy as np
import os
from datetime import datetime


def create_output_directory(base_dir="output"):
    """Crea directorio de salida si no existe"""
    if not os.path.exists(base_dir):
        os.makedirs(base_dir)
        print(f"Directorio creado: {base_dir}")
    return base_dir


def save_image_with_timestamp(image, prefix="capture"):
    """Guarda una imagen con marca de tiempo"""
    output_dir = create_output_directory()
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{prefix}_{timestamp}.jpg"
    filepath = os.path.join(output_dir, filename)
    cv2.imwrite(filepath, image)
    print(f"Imagen guardada: {filepath}")
    return filepath


def resize_image(image, max_width=800, max_height=600):
    """Redimensiona imagen manteniendo proporción"""
    height, width = image.shape[:2]
    
    if width > max_width or height > max_height:
        # Calcular factor de escala
        scale_w = max_width / width
        scale_h = max_height / height
        scale = min(scale_w, scale_h)
        
        # Nueva dimensión
        new_width = int(width * scale)
        new_height = int(height * scale)
        
        resized = cv2.resize(image, (new_width, new_height), interpolation=cv2.INTER_AREA)
        return resized
    
    return image


def draw_text_with_background(image, text, position, font_scale=0.6, thickness=2):
    """Dibuja texto con fondo para mejor legibilidad"""
    font = cv2.FONT_HERSHEY_SIMPLEX
    
    # Obtener tamaño del texto
    (text_width, text_height), baseline = cv2.getTextSize(text, font, font_scale, thickness)
    
    x, y = position
    
    # Dibujar fondo
    cv2.rectangle(image, (x, y - text_height - 10), 
                 (x + text_width + 10, y + 5), (0, 0, 0), -1)
    
    # Dibujar texto
    cv2.putText(image, text, (x + 5, y), font, font_scale, (255, 255, 255), thickness)


def calculate_iou(box1, box2):
    """Calcula Intersection over Union entre dos cajas"""
    x1_1, y1_1, w1, h1 = box1
    x2_1, y2_1, w2, h2 = box2
    
    x1_2 = x1_1 + w1
    y1_2 = y1_1 + h1
    x2_2 = x2_1 + w2
    y2_2 = y2_1 + h2
    
    # Calcular intersección
    x_left = max(x1_1, x2_1)
    y_top = max(y1_1, y2_1)
    x_right = min(x1_2, x2_2)
    y_bottom = min(y1_2, y2_2)
    
    if x_right < x_left or y_bottom < y_top:
        return 0.0
    
    intersection_area = (x_right - x_left) * (y_bottom - y_top)
    
    # Calcular unión
    box1_area = w1 * h1
    box2_area = w2 * h2
    union_area = box1_area + box2_area - intersection_area
    
    iou = intersection_area / union_area if union_area > 0 else 0
    return iou


def non_max_suppression(boxes, confidences, threshold=0.4):
    """Aplica Non-Maximum Suppression para eliminar detecciones duplicadas"""
    if len(boxes) == 0:
        return []
    
    # Convertir a numpy arrays
    boxes = np.array(boxes)
    confidences = np.array(confidences)
    
    # Ordenar por confianza
    indices = np.argsort(confidences)[::-1]
    
    keep = []
    
    while len(indices) > 0:
        # Tomar el de mayor confianza
        current = indices[0]
        keep.append(current)
        
        if len(indices) == 1:
            break
        
        # Calcular IoU con el resto
        current_box = boxes[current]
        rest_boxes = boxes[indices[1:]]
        
        ious = np.array([calculate_iou(current_box, box) for box in rest_boxes])
        
        # Mantener solo los que tienen IoU bajo
        indices = indices[1:][ious < threshold]
    
    return keep


def create_color_palette(n_colors):
    """Crea una paleta de colores distintos"""
    colors = []
    for i in range(n_colors):
        hue = int(180 * i / n_colors)
        color = cv2.cvtColor(np.uint8([[[hue, 255, 255]]]), cv2.COLOR_HSV2BGR)[0][0]
        colors.append(tuple(map(int, color)))
    return colors


def annotate_image(image, detections, show_confidence=True):
    """Anota imagen con detecciones"""
    output = image.copy()
    colors = create_color_palette(len(detections))
    
    for i, detection in enumerate(detections):
        x, y, w, h = detection['bbox']
        label = detection.get('label', 'Objeto')
        confidence = detection.get('confidence', 0.0)
        color = colors[i % len(colors)]
        
        # Dibujar rectángulo
        cv2.rectangle(output, (x, y), (x + w, y + h), color, 2)
        
        # Preparar texto
        if show_confidence:
            text = f"{label}: {confidence:.2%}"
        else:
            text = label
        
        # Dibujar texto con fondo
        draw_text_with_background(output, text, (x, y - 10))
    
    return output


def get_video_info(video_path):
    """Obtiene información de un archivo de video"""
    cap = cv2.VideoCapture(video_path)
    
    if not cap.isOpened():
        return None
    
    info = {
        'fps': int(cap.get(cv2.CAP_PROP_FPS)),
        'width': int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)),
        'height': int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT)),
        'frame_count': int(cap.get(cv2.CAP_PROP_FRAME_COUNT)),
        'duration': int(cap.get(cv2.CAP_PROP_FRAME_COUNT)) / int(cap.get(cv2.CAP_PROP_FPS))
    }
    
    cap.release()
    return info


def create_video_writer(output_path, fps, width, height, codec='mp4v'):
    """Crea un objeto VideoWriter"""
    fourcc = cv2.VideoWriter_fourcc(*codec)
    writer = cv2.VideoWriter(output_path, fourcc, fps, (width, height))
    return writer


def show_image_grid(images, titles=None, grid_size=None):
    """Muestra múltiples imágenes en una cuadrícula"""
    n_images = len(images)
    
    if grid_size is None:
        # Calcular tamaño de cuadrícula automáticamente
        cols = int(np.ceil(np.sqrt(n_images)))
        rows = int(np.ceil(n_images / cols))
    else:
        rows, cols = grid_size
    
    # Crear imagen de cuadrícula
    if len(images[0].shape) == 3:
        grid = np.zeros((rows * images[0].shape[0], cols * images[0].shape[1], 3), dtype=np.uint8)
    else:
        grid = np.zeros((rows * images[0].shape[0], cols * images[0].shape[1]), dtype=np.uint8)
    
    for i, image in enumerate(images):
        row = i // cols
        col = i % cols
        
        y_start = row * image.shape[0]
        y_end = y_start + image.shape[0]
        x_start = col * image.shape[1]
        x_end = x_start + image.shape[1]
        
        if len(grid.shape) == 3 and len(image.shape) == 2:
            image = cv2.cvtColor(image, cv2.COLOR_GRAY2BGR)
        
        grid[y_start:y_end, x_start:x_end] = image
        
        # Agregar título si está disponible
        if titles and i < len(titles):
            cv2.putText(grid, titles[i], (x_start + 10, y_start + 30),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
    
    return grid


def calculate_fps(start_time, frame_count):
    """Calcula FPS actual"""
    elapsed_time = datetime.now() - start_time
    fps = frame_count / elapsed_time.total_seconds() if elapsed_time.total_seconds() > 0 else 0
    return fps


def print_system_info():
    """Imprime información del sistema OpenCV"""
    print("\n" + "="*60)
    print("INFORMACIÓN DEL SISTEMA")
    print("="*60)
    print(f"Versión de OpenCV: {cv2.__version__}")
    print(f"Versión de NumPy: {np.__version__}")
    
    # Verificar soporte de GPU
    if cv2.cuda.getCudaEnabledDeviceCount() > 0:
        print("Soporte CUDA: Sí")
        print(f"Dispositivos CUDA: {cv2.cuda.getCudaEnabledDeviceCount()}")
    else:
        print("Soporte CUDA: No")
    
    # Backends disponibles
    backends = []
    for backend in [cv2.CAP_V4L2, cv2.CAP_GSTREAMER, cv2.CAP_FFMPEG]:
        try:
            cap = cv2.VideoCapture(0, backend)
            if cap.isOpened():
                backends.append(backend)
                cap.release()
        except:
            pass
    
    print(f"Backends de video disponibles: {len(backends)}")
    print("="*60 + "\n")


def validate_image_path(path):
    """Valida que la ruta de imagen sea válida"""
    if not os.path.exists(path):
        print(f"Error: El archivo no existe: {path}")
        return False
    
    valid_extensions = ['.jpg', '.jpeg', '.png', '.bmp', '.tiff', '.webp']
    ext = os.path.splitext(path)[1].lower()
    
    if ext not in valid_extensions:
        print(f"Error: Formato de imagen no soportado: {ext}")
        print(f"Formatos válidos: {', '.join(valid_extensions)}")
        return False
    
    return True


def validate_video_path(path):
    """Valida que la ruta de video sea válida"""
    if not os.path.exists(path):
        print(f"Error: El archivo no existe: {path}")
        return False
    
    valid_extensions = ['.mp4', '.avi', '.mov', '.mkv', '.flv', '.wmv']
    ext = os.path.splitext(path)[1].lower()
    
    if ext not in valid_extensions:
        print(f"Error: Formato de video no soportado: {ext}")
        print(f"Formatos válidos: {', '.join(valid_extensions)}")
        return False
    
    return True


if __name__ == "__main__":
    # Demostración de utilidades
    print_system_info()
    
    # Crear directorio de salida
    create_output_directory()
    
    print("Utilidades cargadas correctamente")
