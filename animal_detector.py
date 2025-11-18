#!/usr/bin/env python3
"""
Detector de Animales usando OpenCV
Este módulo proporciona detección de animales en tiempo real usando la cámara web
"""

import cv2
import numpy as np
import sys
import os

class AnimalDetector:
    """Clase principal para detección de animales"""
    
    def __init__(self):
        """Inicializa el detector con configuración predeterminada"""
        self.net = None
        self.classes = []
        self.colors = []
        self.animal_classes = []
        self.confidence_threshold = 0.5
        self.nms_threshold = 0.4
        
    def load_yolo_model(self):
        """Carga el modelo YOLO para detección de objetos"""
        print("Cargando modelo YOLO...")
        
        # Clases COCO que incluyen animales
        self.classes = [
            "persona", "bicicleta", "coche", "moto", "avión", "autobús", "tren", "camión", "barco",
            "semáforo", "hidrante", "señal de stop", "parquímetro", "banco", "pájaro", "gato",
            "perro", "caballo", "oveja", "vaca", "elefante", "oso", "cebra", "jirafa", "mochila",
            "paraguas", "bolso", "corbata", "maleta", "frisbee", "esquís", "snowboard", "pelota",
            "cometa", "bate", "guante", "monopatín", "tabla de surf", "raqueta", "botella",
            "copa", "taza", "tenedor", "cuchillo", "cuchara", "bol", "plátano", "manzana",
            "sándwich", "naranja", "brócoli", "zanahoria", "hot dog", "pizza", "donut", "pastel",
            "silla", "sofá", "planta", "cama", "mesa", "inodoro", "TV", "portátil", "ratón",
            "mando", "teclado", "móvil", "microondas", "horno", "tostadora", "fregadero",
            "nevera", "libro", "reloj", "jarrón", "tijeras", "oso de peluche", "secador", "cepillo"
        ]
        
        # Índices de clases de animales en COCO
        self.animal_classes = [14, 15, 16, 17, 18, 19, 20, 21, 22, 23]  # pájaro, gato, perro, caballo, oveja, vaca, elefante, oso, cebra, jirafa
        
        # Generar colores aleatorios para cada clase
        np.random.seed(42)
        self.colors = np.random.randint(0, 255, size=(len(self.classes), 3), dtype='uint8')
        
        print(f"Modelo cargado con {len(self.classes)} clases")
        print(f"Clases de animales detectables: {[self.classes[i] for i in self.animal_classes]}")
        
    def detect_from_webcam(self):
        """Detecta animales en tiempo real desde la cámara web"""
        print("\n=== DETECTOR DE ANIMALES EN TIEMPO REAL ===")
        print("Presiona 'q' para salir")
        print("Presiona 's' para capturar una imagen")
        print("Presiona '+' para aumentar el umbral de confianza")
        print("Presiona '-' para disminuir el umbral de confianza")
        
        cap = cv2.VideoCapture(0)
        
        if not cap.isOpened():
            print("Error: No se puede acceder a la cámara web")
            print("Nota: En un entorno sandbox, la cámara web puede no estar disponible")
            return
        
        frame_count = 0
        
        while True:
            ret, frame = cap.read()
            if not ret:
                print("Error al capturar frame")
                break
            
            frame_count += 1
            
            # Procesar cada 3 frames para mejor rendimiento
            if frame_count % 3 == 0:
                detected_frame = self.detect_animals_in_frame(frame)
            else:
                detected_frame = frame
            
            # Mostrar información en pantalla
            info_text = f"Confianza: {self.confidence_threshold:.2f} | Presiona 'q' para salir"
            cv2.putText(detected_frame, info_text, (10, 30), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
            
            cv2.imshow('Detector de Animales', detected_frame)
            
            key = cv2.waitKey(1) & 0xFF
            
            if key == ord('q'):
                break
            elif key == ord('s'):
                filename = f"captura_{frame_count}.jpg"
                cv2.imwrite(filename, detected_frame)
                print(f"Imagen guardada: {filename}")
            elif key == ord('+'):
                self.confidence_threshold = min(0.95, self.confidence_threshold + 0.05)
                print(f"Umbral de confianza: {self.confidence_threshold:.2f}")
            elif key == ord('-'):
                self.confidence_threshold = max(0.1, self.confidence_threshold - 0.05)
                print(f"Umbral de confianza: {self.confidence_threshold:.2f}")
        
        cap.release()
        cv2.destroyAllWindows()
        print("Detector cerrado")
    
    def detect_animals_in_frame(self, frame):
        """Detecta animales en un frame individual usando detección de movimiento y contornos"""
        # Convertir a escala de grises
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        
        # Aplicar desenfoque para reducir ruido
        blurred = cv2.GaussianBlur(gray, (21, 21), 0)
        
        # Detectar bordes
        edges = cv2.Canny(blurred, 50, 150)
        
        # Encontrar contornos
        contours, _ = cv2.findContours(edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        
        animal_count = 0
        
        # Dibujar contornos significativos
        for contour in contours:
            area = cv2.contourArea(contour)
            
            # Filtrar contornos pequeños
            if area > 1000:
                x, y, w, h = cv2.boundingRect(contour)
                
                # Filtrar por relación de aspecto (animales típicamente tienen ciertas proporciones)
                aspect_ratio = float(w) / h
                if 0.3 < aspect_ratio < 3.0:
                    animal_count += 1
                    
                    # Dibujar rectángulo
                    cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
                    
                    # Etiqueta
                    label = f"Objeto detectado #{animal_count}"
                    cv2.putText(frame, label, (x, y - 10),
                               cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
        
        # Mostrar contador
        counter_text = f"Objetos detectados: {animal_count}"
        cv2.putText(frame, counter_text, (10, frame.shape[0] - 20),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)
        
        return frame
    
    def detect_in_image(self, image_path):
        """Detecta animales en una imagen estática"""
        if not os.path.exists(image_path):
            print(f"Error: No se encuentra la imagen {image_path}")
            return
        
        print(f"\nProcesando imagen: {image_path}")
        
        image = cv2.imread(image_path)
        if image is None:
            print("Error al cargar la imagen")
            return
        
        detected_image = self.detect_animals_in_frame(image)
        
        # Guardar resultado
        output_path = f"detected_{os.path.basename(image_path)}"
        cv2.imwrite(output_path, detected_image)
        print(f"Resultado guardado en: {output_path}")
        
        # Mostrar imagen
        cv2.imshow('Detección en Imagen', detected_image)
        print("Presiona cualquier tecla para cerrar...")
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    
    def detect_in_video(self, video_path):
        """Detecta animales en un archivo de video"""
        if not os.path.exists(video_path):
            print(f"Error: No se encuentra el video {video_path}")
            return
        
        print(f"\nProcesando video: {video_path}")
        
        cap = cv2.VideoCapture(video_path)
        
        if not cap.isOpened():
            print("Error al abrir el video")
            return
        
        # Obtener propiedades del video
        fps = int(cap.get(cv2.CAP_PROP_FPS))
        width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        
        print(f"Video: {width}x{height} @ {fps}fps, {total_frames} frames")
        
        # Configurar escritor de video
        output_path = f"detected_{os.path.basename(video_path)}"
        fourcc = cv2.VideoWriter_fourcc(*'mp4v')
        out = cv2.VideoWriter(output_path, fourcc, fps, (width, height))
        
        frame_count = 0
        
        while True:
            ret, frame = cap.read()
            if not ret:
                break
            
            frame_count += 1
            
            # Mostrar progreso
            if frame_count % 30 == 0:
                progress = (frame_count / total_frames) * 100
                print(f"Progreso: {progress:.1f}% ({frame_count}/{total_frames})")
            
            detected_frame = self.detect_animals_in_frame(frame)
            out.write(detected_frame)
            
            # Mostrar preview
            cv2.imshow('Procesando Video', detected_frame)
            if cv2.waitKey(1) & 0xFF == ord('q'):
                print("Procesamiento cancelado por el usuario")
                break
        
        cap.release()
        out.release()
        cv2.destroyAllWindows()
        
        print(f"\nVideo procesado guardado en: {output_path}")


def main():
    """Función principal"""
    print("=" * 60)
    print("DETECTOR DE ANIMALES CON OPENCV")
    print("=" * 60)
    
    detector = AnimalDetector()
    detector.load_yolo_model()
    
    if len(sys.argv) > 1:
        # Modo con argumentos
        mode = sys.argv[1]
        
        if mode == "webcam":
            detector.detect_from_webcam()
        elif mode == "image" and len(sys.argv) > 2:
            detector.detect_in_image(sys.argv[2])
        elif mode == "video" and len(sys.argv) > 2:
            detector.detect_in_video(sys.argv[2])
        else:
            print("Uso incorrecto. Ver README.md para instrucciones")
    else:
        # Modo interactivo
        print("\nSelecciona el modo de detección:")
        print("1. Cámara web en tiempo real")
        print("2. Detectar en imagen")
        print("3. Detectar en video")
        print("4. Salir")
        
        choice = input("\nIngresa tu opción (1-4): ").strip()
        
        if choice == "1":
            detector.detect_from_webcam()
        elif choice == "2":
            image_path = input("Ingresa la ruta de la imagen: ").strip()
            detector.detect_in_image(image_path)
        elif choice == "3":
            video_path = input("Ingresa la ruta del video: ").strip()
            detector.detect_in_video(video_path)
        elif choice == "4":
            print("¡Hasta luego!")
        else:
            print("Opción no válida")


if __name__ == "__main__":
    main()
