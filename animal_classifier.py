#!/usr/bin/env python3
"""
Clasificador de Animales usando OpenCV
Proporciona clasificación de especies animales
"""

import cv2
import numpy as np
import os


class AnimalClassifier:
    """Clasificador de especies animales"""
    
    def __init__(self):
        """Inicializa el clasificador"""
        self.animal_database = self.create_animal_database()
        self.feature_extractor = cv2.SIFT_create()
    
    def create_animal_database(self):
        """Crea una base de datos de características de animales"""
        database = {
            'perro': {
                'nombre': 'Perro',
                'caracteristicas': {
                    'forma': 'cuadrupedo',
                    'tamaño': 'mediano',
                    'colores_comunes': ['marrón', 'negro', 'blanco', 'dorado'],
                    'habitat': 'doméstico'
                },
                'descripcion': 'Mamífero doméstico, mejor amigo del hombre'
            },
            'gato': {
                'nombre': 'Gato',
                'caracteristicas': {
                    'forma': 'cuadrupedo',
                    'tamaño': 'pequeño',
                    'colores_comunes': ['naranja', 'negro', 'blanco', 'gris'],
                    'habitat': 'doméstico'
                },
                'descripcion': 'Mamífero doméstico, cazador ágil'
            },
            'pajaro': {
                'nombre': 'Pájaro',
                'caracteristicas': {
                    'forma': 'bipedo',
                    'tamaño': 'pequeño',
                    'colores_comunes': ['variados'],
                    'habitat': 'aéreo'
                },
                'descripcion': 'Ave voladora, diversas especies'
            },
            'caballo': {
                'nombre': 'Caballo',
                'caracteristicas': {
                    'forma': 'cuadrupedo',
                    'tamaño': 'grande',
                    'colores_comunes': ['marrón', 'negro', 'blanco'],
                    'habitat': 'campo'
                },
                'descripcion': 'Mamífero grande, usado para transporte'
            },
            'vaca': {
                'nombre': 'Vaca',
                'caracteristicas': {
                    'forma': 'cuadrupedo',
                    'tamaño': 'grande',
                    'colores_comunes': ['blanco y negro', 'marrón'],
                    'habitat': 'granja'
                },
                'descripcion': 'Mamífero de granja, produce leche'
            },
            'oveja': {
                'nombre': 'Oveja',
                'caracteristicas': {
                    'forma': 'cuadrupedo',
                    'tamaño': 'mediano',
                    'colores_comunes': ['blanco', 'negro'],
                    'habitat': 'granja'
                },
                'descripcion': 'Mamífero de granja, produce lana'
            },
            'elefante': {
                'nombre': 'Elefante',
                'caracteristicas': {
                    'forma': 'cuadrupedo',
                    'tamaño': 'muy grande',
                    'colores_comunes': ['gris'],
                    'habitat': 'salvaje'
                },
                'descripcion': 'Mamífero más grande terrestre, con trompa'
            },
            'leon': {
                'nombre': 'León',
                'caracteristicas': {
                    'forma': 'cuadrupedo',
                    'tamaño': 'grande',
                    'colores_comunes': ['dorado', 'marrón'],
                    'habitat': 'salvaje'
                },
                'descripcion': 'Felino grande, rey de la selva'
            },
            'tigre': {
                'nombre': 'Tigre',
                'caracteristicas': {
                    'forma': 'cuadrupedo',
                    'tamaño': 'grande',
                    'colores_comunes': ['naranja con rayas negras'],
                    'habitat': 'salvaje'
                },
                'descripcion': 'Felino grande con rayas características'
            },
            'oso': {
                'nombre': 'Oso',
                'caracteristicas': {
                    'forma': 'cuadrupedo',
                    'tamaño': 'grande',
                    'colores_comunes': ['marrón', 'negro', 'blanco'],
                    'habitat': 'salvaje'
                },
                'descripcion': 'Mamífero grande, omnívoro'
            }
        }
        return database
    
    def extract_shape_features(self, contour):
        """Extrae características de forma de un contorno"""
        features = {}
        
        # Área
        features['area'] = cv2.contourArea(contour)
        
        # Perímetro
        features['perimeter'] = cv2.arcLength(contour, True)
        
        # Relación de aspecto
        x, y, w, h = cv2.boundingRect(contour)
        features['aspect_ratio'] = float(w) / h if h > 0 else 0
        
        # Extensión (área del contorno / área del rectángulo delimitador)
        rect_area = w * h
        features['extent'] = float(features['area']) / rect_area if rect_area > 0 else 0
        
        # Solidez (área del contorno / área del casco convexo)
        hull = cv2.convexHull(contour)
        hull_area = cv2.contourArea(hull)
        features['solidity'] = float(features['area']) / hull_area if hull_area > 0 else 0
        
        # Circularidad
        if features['perimeter'] > 0:
            features['circularity'] = 4 * np.pi * features['area'] / (features['perimeter'] ** 2)
        else:
            features['circularity'] = 0
        
        return features
    
    def classify_by_shape(self, features):
        """Clasifica animal basándose en características de forma"""
        aspect_ratio = features['aspect_ratio']
        circularity = features['circularity']
        area = features['area']
        
        # Reglas simples de clasificación
        if circularity > 0.7:
            return 'pajaro', 0.6  # Forma más circular
        elif aspect_ratio > 1.5:
            return 'perro', 0.5  # Forma más alargada
        elif aspect_ratio < 0.7:
            return 'pajaro', 0.5  # Forma vertical
        elif area > 50000:
            return 'caballo', 0.4  # Objeto grande
        else:
            return 'gato', 0.4  # Por defecto
    
    def classify_by_color(self, image, mask):
        """Clasifica animal basándose en color dominante"""
        # Aplicar máscara
        masked_image = cv2.bitwise_and(image, image, mask=mask)
        
        # Convertir a HSV
        hsv = cv2.cvtColor(masked_image, cv2.COLOR_BGR2HSV)
        
        # Calcular histograma de matiz
        hist = cv2.calcHist([hsv], [0], mask, [180], [0, 180])
        
        # Encontrar color dominante
        dominant_hue = np.argmax(hist)
        
        # Clasificar por color
        if 0 <= dominant_hue < 15 or 165 <= dominant_hue < 180:
            return 'perro', 0.5  # Rojo/Marrón
        elif 15 <= dominant_hue < 30:
            return 'tigre', 0.6  # Naranja
        elif 30 <= dominant_hue < 90:
            return 'pajaro', 0.5  # Verde/Amarillo
        elif 90 <= dominant_hue < 130:
            return 'pajaro', 0.6  # Azul
        else:
            return 'gato', 0.4  # Otros
    
    def classify_animal(self, image, contour):
        """Clasifica un animal detectado"""
        # Extraer características de forma
        shape_features = self.extract_shape_features(contour)
        
        # Crear máscara del contorno
        mask = np.zeros(image.shape[:2], dtype=np.uint8)
        cv2.drawContours(mask, [contour], -1, 255, -1)
        
        # Clasificar por forma
        shape_class, shape_conf = self.classify_by_shape(shape_features)
        
        # Clasificar por color
        color_class, color_conf = self.classify_by_color(image, mask)
        
        # Combinar resultados (dar más peso a la forma)
        if shape_conf > color_conf:
            final_class = shape_class
            final_conf = shape_conf * 0.7 + color_conf * 0.3
        else:
            final_class = color_class
            final_conf = color_conf * 0.7 + shape_conf * 0.3
        
        return final_class, final_conf
    
    def get_animal_info(self, animal_class):
        """Obtiene información sobre un animal clasificado"""
        if animal_class in self.animal_database:
            return self.animal_database[animal_class]
        else:
            return {
                'nombre': 'Desconocido',
                'caracteristicas': {},
                'descripcion': 'Animal no identificado'
            }
    
    def analyze_image(self, image_path):
        """Analiza una imagen y clasifica animales"""
        if not os.path.exists(image_path):
            print(f"Error: No se encuentra la imagen {image_path}")
            return
        
        print(f"\nAnalizando imagen: {image_path}")
        
        image = cv2.imread(image_path)
        if image is None:
            print("Error al cargar la imagen")
            return
        
        # Preprocesar imagen
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        blurred = cv2.GaussianBlur(gray, (5, 5), 0)
        edges = cv2.Canny(blurred, 50, 150)
        
        # Encontrar contornos
        contours, _ = cv2.findContours(edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        
        print(f"Contornos encontrados: {len(contours)}")
        
        results = []
        output_image = image.copy()
        
        # Analizar cada contorno
        for i, contour in enumerate(contours):
            area = cv2.contourArea(contour)
            
            # Filtrar contornos pequeños
            if area > 1000:
                # Clasificar
                animal_class, confidence = self.classify_animal(image, contour)
                
                # Obtener información
                animal_info = self.get_animal_info(animal_class)
                
                # Dibujar resultado
                x, y, w, h = cv2.boundingRect(contour)
                color = (0, 255, 0) if confidence > 0.5 else (0, 255, 255)
                cv2.rectangle(output_image, (x, y), (x + w, y + h), color, 2)
                
                label = f"{animal_info['nombre']}: {confidence:.2f}"
                cv2.putText(output_image, label, (x, y - 10),
                           cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, 2)
                
                results.append({
                    'clase': animal_class,
                    'nombre': animal_info['nombre'],
                    'confianza': confidence,
                    'descripcion': animal_info['descripcion'],
                    'bbox': (x, y, w, h)
                })
        
        # Mostrar resultados
        print(f"\n{'='*60}")
        print("RESULTADOS DE CLASIFICACIÓN")
        print(f"{'='*60}")
        
        for i, result in enumerate(results, 1):
            print(f"\nAnimal #{i}:")
            print(f"  Clase: {result['nombre']}")
            print(f"  Confianza: {result['confianza']:.2%}")
            print(f"  Descripción: {result['descripcion']}")
            print(f"  Ubicación: x={result['bbox'][0]}, y={result['bbox'][1]}")
        
        # Guardar resultado
        output_path = f"classified_{os.path.basename(image_path)}"
        cv2.imwrite(output_path, output_image)
        print(f"\nImagen clasificada guardada en: {output_path}")
        
        return results
    
    def list_animals(self):
        """Lista todos los animales en la base de datos"""
        print("\n" + "="*60)
        print("BASE DE DATOS DE ANIMALES")
        print("="*60)
        
        for key, animal in self.animal_database.items():
            print(f"\n{animal['nombre'].upper()}")
            print(f"  Descripción: {animal['descripcion']}")
            print(f"  Forma: {animal['caracteristicas']['forma']}")
            print(f"  Tamaño: {animal['caracteristicas']['tamaño']}")
            print(f"  Colores: {', '.join(animal['caracteristicas']['colores_comunes'])}")
            print(f"  Hábitat: {animal['caracteristicas']['habitat']}")


def main():
    """Función principal"""
    print("="*60)
    print("CLASIFICADOR DE ANIMALES")
    print("="*60)
    
    classifier = AnimalClassifier()
    
    print("\nOpciones:")
    print("1. Clasificar imagen")
    print("2. Ver base de datos de animales")
    print("3. Salir")
    
    choice = input("\nSelecciona una opción (1-3): ").strip()
    
    if choice == "1":
        image_path = input("Ingresa la ruta de la imagen: ").strip()
        classifier.analyze_image(image_path)
    elif choice == "2":
        classifier.list_animals()
    elif choice == "3":
        print("¡Hasta luego!")
    else:
        print("Opción no válida")


if __name__ == "__main__":
    main()
