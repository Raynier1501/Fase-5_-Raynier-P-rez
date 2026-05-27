# =====================================================================
# Curso: Fundamentos de Programación (Código: 213022)
# Fase 5 - Evaluación Final POA
# Estudiante: Raynier Pérez Padilla
# Programa: Ingeniería Multimedia
# Problema Seleccionado: Problema 4 - Videoteca Digital
# =====================================================================

def contar_titulos_populares_recientes(matriz, umbral_calificacion, ano_limite):
    """
    Función encargada de recorrer la matriz de la videoteca y contar
    cuántos títulos cumplen simultáneamente con los criterios de
    calificación y año de lanzamiento mínimos.
    """
    conteo_total = 0
    
    # Recorremos cada fila (película) dentro de la matriz
    for pelicula in matriz:
        # Extraemos los datos según la estructura de la matriz:
        # [Título (0), Año de Lanzamiento (1), Calificación (2), Género (3)]
        ano_lanzamiento = pelicula[1]
        calificacion = pelicula[2]
        
        # Aplicamos la lógica de negocio acordada
        if calificacion >= umbral_calificacion and ano_lanzamiento >= ano_limite:
            conteo_total += 1
            
    return conteo_total


def main():
    print("====================================================")
    print("      SISTEMA DE AUDITORÍA - VIDEOTECA DIGITAL      ")
    print("====================================================\n")
    
    # 1. Definición de la matriz con 7 títulos (Datos iniciales)
    # Formato: [Título, Año de Lanzamiento, Calificación (1-10), Género]
    videoteca = [
        ["Inception", 2010, 8.8, "Sci-Fi"],
        ["Interstellar", 2014, 8.6, "Sci-Fi"],
        ["The Dark Knight", 2008, 9.0, "Action"],
        ["Avatar: The Way of Water", 2022, 7.6, "Sci-Fi"],
        ["Oppenheimer", 2023, 8.4, "Biography"],
        ["Dune: Part Two", 2024, 8.6, "Sci-Fi"],
        ["Everything Everywhere All at Once", 2022, 7.8, "Comedy"]
    ]
    
    # 2. Definición de umbrales para la búsqueda
    umbral_cali = 8.0
    ano_lim = 2020
    
    print(f"Criterios de búsqueda activos:")
    print(f"- Calificación mínima requerida: {umbral_cali}")
    print(f"- Año de lanzamiento a partir de: {ano_lim}\n")
    
    # 3. Llamado al módulo/función de conteo
    resultado = contar_titulos_populares_recientes(videoteca, umbral_cali, ano_lim)
    
    # 4. Salida oficial de resultados
    print("----------------------------------------------------")
    print(f"RESULTADO: El total de títulos que cumplen con")
    print(f"ambos criterios es: {resultado}")
    print("----------------------------------------------------")

# Punto de entrada para ejecutar el programa estructurado
if __name__ == "__main__":
    main()