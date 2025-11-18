#!/usr/bin/env python3
"""
Procesador de Imágenes para Detección de Animales
Proporciona funciones avanzadas de procesamiento de imágenes
"""

import cv2
import numpy as np
from PIL import Image
import os


class ImageProcessor:
    """Clase para procesamiento avanzado de imágenes"""
    
    def __init__(self):
        """Inicializa el procesador de imágenes"""
        self.cascade_classifiers = {}
        self.load_cascade_classifiers()
    
    def load_cascade_classifiers(self):
        """Carga clasificadores en cascada de Haar para detección"""
        # Intentar cargar clasificadores comunes
        cascades = {
            'frontal_face': 'haarcascade_frontalface_default.xml',
            'eye': 'haarcascade_eye.xml',
            'full_body': 'haarcascade_fullbody.xml',
            'upper_body': 'haarcascade_upperbody.xml'
        }
        
        for name, cascade_file in cascades.items():
            try:
                cascade_path = cv2.data.haarcascades + cascade_file
                classifier = cv2.CascadeClassifier(cascade_path)
                if not classifier.empty():
                    self.cascade_classifiers[name] = classifier
                    print(f"Clasificador cargado: {name}")
            except Exception as e:
                print(f"No se pudo cargar {name}: {e}")
    
    def detect_motion(self, frame1, frame2):
        """Detecta movimiento entre dos frames"""
        # Convertir a escala de grises
        gray1 = cv2.cvtColor(frame1, cv2.COLOR_BGR2GRAY)
        gray2 = cv2.cvtColor(frame2, cv2.COLOR_BGR2GRAY)
        
        # Calcular diferencia absoluta
        diff = cv2.absdiff(gray1, gray2)
        
        # Aplicar umbral
        _, thresh = cv2.threshold(diff, 30, 255, cv2.THRESH_BINARY)
        
        # Dilatar para llenar huecos
        kernel = np.ones((5, 5), np.uint8)
        dilated = cv2.dilate(thresh, kernel, iterations=2)
        
        # Encontrar contornos
        contours, _ = cv2.findContours(dilated, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        
        return contours
    
    def apply_color_detection(self, frame, color_range):
        """Detecta objetos por rango de color"""
        # Convertir a HSV
        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
        
        # Crear máscara
        lower = np.array(color_range['lower'])
        upper = np.array(color_range['upper'])
        mask = cv2.inRange(hsv, lower, upper)
        
        # Aplicar operaciones morfológicas
        kernel = np.ones((5, 5), np.uint8)
        mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)
        mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel)
        
        # Encontrar contornos
        contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        
        return contours, mask
    
    def enhance_image(self, image):
        """Mejora la calidad de la imagen"""
        # Convertir a LAB
        lab = cv2.cvtColor(image, cv2.COLOR_BGR2LAB)
        l, a, b = cv2.split(lab)
        
        # Aplicar CLAHE (Contrast Limited Adaptive Histogram Equalization)
        clahe = cv2.createCLAHE(clipLimit=3.0, tileGridSize=(8, 8))
        l = clahe.apply(l)
        
        # Combinar canales
        enhanced_lab = cv2.merge([l, a, b])
        enhanced = cv2.cvtColor(enhanced_lab, cv2.COLOR_LAB2BGR)
        
        return enhanced
    
    def apply_filters(self, image, filter_type='none'):
        """Aplica diferentes filtros a la imagen"""
        if filter_type == 'blur':
            return cv2.GaussianBlur(image, (15, 15), 0)
        elif filter_type == 'sharpen':
            kernel = np.array([[-1, -1, -1],
                             [-1,  9, -1],
                             [-1, -1, -1]])
            return cv2.filter2D(image, -1, kernel)
        elif filter_type == 'edge':
            gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
            edges = cv2.Canny(gray, 100, 200)
            return cv2.cvtColor(edges, cv2.COLOR_GRAY2BGR)
        elif filter_type == 'cartoon':
            # Efecto cartoon
            gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
            gray = cv2.medianBlur(gray, 5)
            edges = cv2.adaptiveThreshold(gray, 255, cv2.ADAPTIVE_THRESH_MEAN_C,
                                         cv2.THRESH_BINARY, 9, 9)
            color = cv2.bilateralFilter(image, 9, 300, 300)
            cartoon = cv2.bitwise_and(color, color, mask=edges)
            return cartoon
        else:
            return image
    
    def segment_background(self, image):
        """Segmenta el fondo de la imagen"""
        # Convertir a escala de grises
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        
        # Aplicar umbral de Otsu
        _, thresh = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
        
        # Operaciones morfológicas
        kernel = np.ones((3, 3), np.uint8)
        opening = cv2.morphologyEx(thresh, cv2.MORPH_OPEN, kernel, iterations=2)
        
        # Área de fondo seguro
        sure_bg = cv2.dilate(opening, kernel, iterations=3)
        
        # Área de primer plano seguro
        dist_transform = cv2.distanceTransform(opening, cv2.DIST_L2, 5)
        _, sure_fg = cv2.threshold(dist_transform, 0.7 * dist_transform.max(), 255, 0)
        
        # Área desconocida
        sure_fg = np.uint8(sure_fg)
        unknown = cv2.subtract(sure_bg, sure_fg)
        
        return sure_fg, sure_bg, unknown
    
    def create_animal_mask(self, image):
        """Crea una máscara para aislar posibles animales"""
        # Convertir a HSV
        hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
        
        # Rangos de color comunes en animales (marrón, negro, blanco, gris)
        # Marrón
        lower_brown = np.array([10, 50, 50])
        upper_brown = np.array([30, 255, 200])
        mask_brown = cv2.inRange(hsv, lower_brown, upper_brown)
        
        # Negro/Gris
        lower_gray = np.array([0, 0, 0])
        upper_gray = np.array([180, 50, 100])
        mask_gray = cv2.inRange(hsv, lower_gray, upper_gray)
        
        # Blanco
        lower_white = np.array([0, 0, 200])
        upper_white = np.array([180, 30, 255])
        mask_white = cv2.inRange(hsv, lower_white, upper_white)
        
        # Combinar máscaras
        combined_mask = cv2.bitwise_or(mask_brown, mask_gray)
        combined_mask = cv2.bitwise_or(combined_mask, mask_white)
        
        # Limpiar máscara
        kernel = np.ones((5, 5), np.uint8)
        combined_mask = cv2.morphologyEx(combined_mask, cv2.MORPH_CLOSE, kernel)
        combined_mask = cv2.morphologyEx(combined_mask, cv2.MORPH_OPEN, kernel)
        
        return combined_mask
    
    def extract_features(self, image):
        """Extrae características de la imagen"""
        features = {}
        
        # Histograma de color
        for i, color in enumerate(['blue', 'green', 'red']):
            hist = cv2.calcHist([image], [i], None, [256], [0, 256])
            features[f'{color}_hist'] = hist.flatten()
        
        # Textura (usando desviación estándar local)
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        features['texture_std'] = np.std(gray)
        features['texture_mean'] = np.mean(gray)
        
        # Bordes
        edges = cv2.Canny(gray, 100, 200)
        features['edge_density'] = np.sum(edges > 0) / edges.size
        
        return features
    
    def draw_detection_info(self, image, detections):
        """Dibuja información de detección en la imagen"""
        output = image.copy()
        
        for i, detection in enumerate(detections):
            x, y, w, h = detection['bbox']
            label = detection.get('label', 'Objeto')
            confidence = detection.get('confidence', 0.0)
            
            # Color basado en confianza
            if confidence > 0.7:
                color = (0, 255, 0)  # Verde
            elif confidence > 0.4:
                color = (0, 255, 255)  # Amarillo
            else:
                color = (0, 0, 255)  # Rojo
            
            # Dibujar rectángulo
            cv2.rectangle(output, (x, y), (x + w, y + h), color, 2)
            
            # Dibujar etiqueta
            text = f"{label}: {confidence:.2f}"
            text_size = cv2.getTextSize(text, cv2.FONT_HERSHEY_SIMPLEX, 0.5, 2)[0]
            cv2.rectangle(output, (x, y - text_size[1] - 10), 
                         (x + text_size[0], y), color, -1)
            cv2.putText(output, text, (x, y - 5),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 2)
        
        return output


def demo_image_processing():
    """Demostración de procesamiento de imágenes"""
    print("\n=== DEMO DE PROCESAMIENTO DE IMÁGENES ===\n")
    
    processor = ImageProcessor()
    
    # Crear imagen de prueba
    test_image = np.zeros((480, 640, 3), dtype=np.uint8)
    
    # Dibujar formas simulando animales
    cv2.circle(test_image, (200, 200), 50, (139, 69, 19), -1)  # Círculo marrón
    cv2.ellipse(test_image, (400, 300), (80, 40), 0, 0, 360, (128, 128, 128), -1)  # Elipse gris
    cv2.rectangle(test_image, (100, 350), (200, 450), (255, 255, 255), -1)  # Rectángulo blanco
    
    print("Imagen de prueba creada")
    
    # Aplicar diferentes filtros
    filters = ['blur', 'sharpen', 'edge', 'cartoon']
    
    for filter_type in filters:
        filtered = processor.apply_filters(test_image, filter_type)
        output_path = f"test_{filter_type}.jpg"
        cv2.imwrite(output_path, filtered)
        print(f"Filtro '{filter_type}' aplicado -> {output_path}")
    
    # Crear máscara de animales
    mask = processor.create_animal_mask(test_image)
    cv2.imwrite("test_mask.jpg", mask)
    print("Máscara de animales creada -> test_mask.jpg")
    
    # Mejorar imagen
    enhanced = processor.enhance_image(test_image)
    cv2.imwrite("test_enhanced.jpg", enhanced)
    print("Imagen mejorada -> test_enhanced.jpg")
    
    print("\n¡Demo completada! Revisa los archivos generados.")


if __name__ == "__main__":
    demo_image_processing()
