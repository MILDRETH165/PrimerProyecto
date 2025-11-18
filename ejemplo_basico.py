#!/usr/bin/env python3
"""
Ejemplo Básico de Detección de Animales
Tutorial paso a paso para principiantes
"""

import cv2
import numpy as np

def ejemplo_1_cargar_imagen():
    """Ejemplo 1: Cargar y mostrar una imagen"""
    print("\n=== EJEMPLO 1: Cargar y Mostrar Imagen ===")
    
    # Crear una imagen de prueba
    imagen = np.zeros((400, 600, 3), dtype=np.uint8)
    
    # Dibujar un "animal" simple (círculo)
    cv2.circle(imagen, (300, 200), 80, (139, 69, 19), -1)  # Cuerpo marrón
    cv2.circle(imagen, (260, 160), 20, (139, 69, 19), -1)  # Oreja izquierda
    cv2.circle(imagen, (340, 160), 20, (139, 69, 19), -1)  # Oreja derecha
    cv2.circle(imagen, (280, 190), 10, (0, 0, 0), -1)      # Ojo izquierdo
    cv2.circle(imagen, (320, 190), 10, (0, 0, 0), -1)      # Ojo derecho
    
    # Guardar imagen
    cv2.imwrite('ejemplo_animal.jpg', imagen)
    print("✓ Imagen creada: ejemplo_animal.jpg")
    
    return imagen


def ejemplo_2_detectar_bordes(imagen):
    """Ejemplo 2: Detectar bordes en la imagen"""
    print("\n=== EJEMPLO 2: Detección de Bordes ===")
    
    # Convertir a escala de grises
    gris = cv2.cvtColor(imagen, cv2.COLOR_BGR2GRAY)
    print("✓ Imagen convertida a escala de grises")
    
    # Aplicar desenfoque para reducir ruido
    desenfocada = cv2.GaussianBlur(gris, (5, 5), 0)
    print("✓ Desenfoque aplicado")
    
    # Detectar bordes con Canny
    bordes = cv2.Canny(desenfocada, 50, 150)
    print("✓ Bordes detectados")
    
    # Guardar resultado
    cv2.imwrite('ejemplo_bordes.jpg', bordes)
    print("✓ Resultado guardado: ejemplo_bordes.jpg")
    
    return bordes


def ejemplo_3_encontrar_contornos(imagen, bordes):
    """Ejemplo 3: Encontrar y dibujar contornos"""
    print("\n=== EJEMPLO 3: Encontrar Contornos ===")
    
    # Encontrar contornos
    contornos, _ = cv2.findContours(bordes, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    print(f"✓ Contornos encontrados: {len(contornos)}")
    
    # Crear copia de la imagen para dibujar
    resultado = imagen.copy()
    
    # Dibujar todos los contornos
    cv2.drawContours(resultado, contornos, -1, (0, 255, 0), 2)
    print("✓ Contornos dibujados")
    
    # Guardar resultado
    cv2.imwrite('ejemplo_contornos.jpg', resultado)
    print("✓ Resultado guardado: ejemplo_contornos.jpg")
    
    return contornos


def ejemplo_4_analizar_contornos(imagen, contornos):
    """Ejemplo 4: Analizar características de contornos"""
    print("\n=== EJEMPLO 4: Análisis de Contornos ===")
    
    resultado = imagen.copy()
    
    for i, contorno in enumerate(contornos):
        # Calcular área
        area = cv2.contourArea(contorno)
        
        # Filtrar contornos pequeños
        if area > 100:
            # Obtener rectángulo delimitador
            x, y, w, h = cv2.boundingRect(contorno)
            
            # Calcular relación de aspecto
            aspecto = float(w) / h if h > 0 else 0
            
            # Dibujar rectángulo
            cv2.rectangle(resultado, (x, y), (x + w, y + h), (0, 255, 0), 2)
            
            # Agregar etiqueta
            etiqueta = f"Animal #{i+1}"
            cv2.putText(resultado, etiqueta, (x, y - 10),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
            
            print(f"  Contorno {i+1}:")
            print(f"    - Área: {area:.0f} píxeles")
            print(f"    - Dimensiones: {w}x{h}")
            print(f"    - Relación de aspecto: {aspecto:.2f}")
    
    # Guardar resultado
    cv2.imwrite('ejemplo_analisis.jpg', resultado)
    print("✓ Resultado guardado: ejemplo_analisis.jpg")
    
    return resultado


def ejemplo_5_deteccion_color(imagen):
    """Ejemplo 5: Detección por color"""
    print("\n=== EJEMPLO 5: Detección por Color ===")
    
    # Convertir a HSV
    hsv = cv2.cvtColor(imagen, cv2.COLOR_BGR2HSV)
    print("✓ Imagen convertida a HSV")
    
    # Definir rango de color marrón (para detectar el "animal")
    color_bajo = np.array([10, 50, 50])
    color_alto = np.array([30, 255, 200])
    
    # Crear máscara
    mascara = cv2.inRange(hsv, color_bajo, color_alto)
    print("✓ Máscara de color creada")
    
    # Aplicar la máscara a la imagen original
    resultado = cv2.bitwise_and(imagen, imagen, mask=mascara)
    print("✓ Máscara aplicada")
    
    # Guardar resultados
    cv2.imwrite('ejemplo_mascara.jpg', mascara)
    cv2.imwrite('ejemplo_color.jpg', resultado)
    print("✓ Resultados guardados: ejemplo_mascara.jpg, ejemplo_color.jpg")
    
    return mascara, resultado


def ejemplo_6_mejorar_imagen(imagen):
    """Ejemplo 6: Mejorar calidad de imagen"""
    print("\n=== EJEMPLO 6: Mejora de Imagen ===")
    
    # Convertir a LAB
    lab = cv2.cvtColor(imagen, cv2.COLOR_BGR2LAB)
    l, a, b = cv2.split(lab)
    
    # Aplicar CLAHE (mejora de contraste)
    clahe = cv2.createCLAHE(clipLimit=3.0, tileGridSize=(8, 8))
    l_mejorado = clahe.apply(l)
    print("✓ CLAHE aplicado")
    
    # Combinar canales
    lab_mejorado = cv2.merge([l_mejorado, a, b])
    resultado = cv2.cvtColor(lab_mejorado, cv2.COLOR_LAB2BGR)
    print("✓ Imagen mejorada")
    
    # Guardar resultado
    cv2.imwrite('ejemplo_mejorado.jpg', resultado)
    print("✓ Resultado guardado: ejemplo_mejorado.jpg")
    
    return resultado


def ejemplo_7_filtros(imagen):
    """Ejemplo 7: Aplicar diferentes filtros"""
    print("\n=== EJEMPLO 7: Aplicación de Filtros ===")
    
    # Filtro de desenfoque
    desenfoque = cv2.GaussianBlur(imagen, (15, 15), 0)
    cv2.imwrite('ejemplo_filtro_blur.jpg', desenfoque)
    print("✓ Filtro de desenfoque aplicado")
    
    # Filtro de afilado
    kernel_afilado = np.array([[-1, -1, -1],
                               [-1,  9, -1],
                               [-1, -1, -1]])
    afilado = cv2.filter2D(imagen, -1, kernel_afilado)
    cv2.imwrite('ejemplo_filtro_sharp.jpg', afilado)
    print("✓ Filtro de afilado aplicado")
    
    # Detección de bordes
    gris = cv2.cvtColor(imagen, cv2.COLOR_BGR2GRAY)
    bordes = cv2.Canny(gris, 100, 200)
    cv2.imwrite('ejemplo_filtro_edges.jpg', bordes)
    print("✓ Filtro de bordes aplicado")
    
    print("✓ Todos los filtros guardados")


def tutorial_completo():
    """Ejecuta el tutorial completo paso a paso"""
    print("="*60)
    print("TUTORIAL COMPLETO DE DETECCIÓN DE ANIMALES CON OPENCV")
    print("="*60)
    
    # Ejemplo 1: Cargar imagen
    imagen = ejemplo_1_cargar_imagen()
    
    # Ejemplo 2: Detectar bordes
    bordes = ejemplo_2_detectar_bordes(imagen)
    
    # Ejemplo 3: Encontrar contornos
    contornos = ejemplo_3_encontrar_contornos(imagen, bordes)
    
    # Ejemplo 4: Analizar contornos
    ejemplo_4_analizar_contornos(imagen, contornos)
    
    # Ejemplo 5: Detección por color
    ejemplo_5_deteccion_color(imagen)
    
    # Ejemplo 6: Mejorar imagen
    ejemplo_6_mejorar_imagen(imagen)
    
    # Ejemplo 7: Aplicar filtros
    ejemplo_7_filtros(imagen)
    
    print("\n" + "="*60)
    print("TUTORIAL COMPLETADO")
    print("="*60)
    print("\nArchivos generados:")
    print("  - ejemplo_animal.jpg (imagen original)")
    print("  - ejemplo_bordes.jpg (detección de bordes)")
    print("  - ejemplo_contornos.jpg (contornos detectados)")
    print("  - ejemplo_analisis.jpg (análisis de contornos)")
    print("  - ejemplo_mascara.jpg (máscara de color)")
    print("  - ejemplo_color.jpg (detección por color)")
    print("  - ejemplo_mejorado.jpg (imagen mejorada)")
    print("  - ejemplo_filtro_blur.jpg (filtro desenfoque)")
    print("  - ejemplo_filtro_sharp.jpg (filtro afilado)")
    print("  - ejemplo_filtro_edges.jpg (filtro bordes)")
    print("\n¡Revisa los archivos generados para ver los resultados!")


if __name__ == "__main__":
    tutorial_completo()
