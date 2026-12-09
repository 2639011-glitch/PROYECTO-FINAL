import random
import numpy as np
import modulo_fisico as mf  # Importamos la calculadora física del Paso 5.2

# ==========================================
# 1. PARÁMETROS DEL ALGORITMO GENÉTICO
# ==========================================
TAMANO_POBLACION = 40    # Número de geometrías candidatas por generación
GENERACIONES = 50        # Número de ciclos de evolución
TASA_CRUZA = 0.8         # 80% de probabilidad de cruza entre padres
TASA_MUTACION = 0.15     # 15% de probabilidad de mutación en un hijo

# Límites físicos para maquinado CNC en mm:
# [w_c_in, h_c_in, w_c_out, h_c_out, w_a_in, h_a_in, w_a_out, h_a_out]
LIMITES = [
    (0.5, 2.0), (0.3, 1.5), (0.5, 2.0), (0.3, 1.5),  # Cátodo
    (0.5, 2.0), (0.3, 1.5), (0.5, 2.0), (0.3, 1.5)   # Ánodo
]

# ==========================================
# 2. FUNCIONES DEL ALGORITMO GENÉTICO
# ==========================================

def crear_individuo():
    """Genera un cromosoma aleatorio dentro de los límites de maquinado CNC."""
    return [random.uniform(l_min, l_max) for l_min, l_max in LIMITES]

def crear_poblacion_inicial():
    """Crea la población inicial de geometrías."""
    return [crear_individuo() for _ in range(TAMANO_POBLACION)]

def seleccion_torneo(poblacion, aptitudes, k=3):
    """
    Selecciona un padre mediante torneo: escoge k individuos al azar 
    y gana el que tenga la menor aptitud (menor costo f(x)).
    """
    indices = random.sample(range(len(poblacion)), k)
    mejor_idx = min(indices, key=lambda idx: aptitudes[idx])
    return poblacion[mejor_idx].copy()

def cruza_aritmetica(padre1, padre2):
    """Combina la información de dos padres con un factor de mezcla alpha."""
    if random.random() < TASA_CRUZA:
        alpha = random.random()
        hijo1 = [alpha * p1 + (1.0 - alpha) * p2 for p1, p2 in zip(padre1, padre2)]
        hijo2 = [(1.0 - alpha) * p1 + alpha * p2 for p1, p2 in zip(padre1, padre2)]
        return hijo1, hijo2
    return padre1.copy(), padre2.copy()

def mutacion_gaussiana(individuo):
    """Aplica pequeñas variaciones aleatorias para explorar nuevas geometrías."""
    for i in range(len(individuo)):
        if random.random() < TASA_MUTACION:
            l_min, l_max = LIMITES[i]
            ruido = random.gauss(0, (l_max - l_min) * 0.05)
            individuo[i] = float(np.clip(individuo[i] + ruido, l_min, l_max))
    return individuo

# ==========================================
# 3. BUCLE PRINCIPAL DE EVOLUCIÓN
# ==========================================
def ejecutar_algoritmo_genetico():
    print("==================================================")
    print("   INICIANDO OPTIMIZACIÓN DE CANALES CÓNICOS      ")
    print("==================================================\n")
    
    poblacion = crear_poblacion_inicial()
    
    mejor_global = None
    mejor_costo_global = float('inf')

    for gen in range(1, GENERACIONES + 1):
        # 1. Evaluar la aptitud de toda la población mediante modulo_fisico
        aptitudes = [mf.evaluar_aptitud(ind) for ind in poblacion]

        # 2. Identificar y guardar al mejor individuo de la generación
        min_costo = min(aptitudes)
        idx_mejor = aptitudes.index(min_costo)

        if min_costo < mejor_costo_global:
            mejor_costo_global = min_costo
            mejor_global = poblacion[idx_mejor].copy()

        # Imprimir progreso cada 10 generaciones
        if gen == 1 or gen % 10 == 0:
            print(f"Generación {gen:2d} | Mejor costo f(x): {mejor_costo_global:.5f}")

        # 3. Crear la nueva generación
        nueva_poblacion = []
        
        # Elitismo: Conservar al mejor individuo sin modificaciones
        nueva_poblacion.append(mejor_global.copy())

        # Completar la población con selección, cruza y mutación
        while len(nueva_poblacion) < TAMANO_POBLACION:
            padre1 = seleccion_torneo(poblacion, aptitudes)
            padre2 = seleccion_torneo(poblacion, aptitudes)
            
            hijo1, hijo2 = cruza_aritmetica(padre1, padre2)
            
            nueva_poblacion.append(mutacion_gaussiana(hijo1))
            if len(nueva_poblacion) < TAMANO_POBLACION:
                nueva_poblacion.append(mutacion_gaussiana(hijo2))

        poblacion = nueva_poblacion

    print("\n==================================================")
    print("       OPTIMIZACIÓN COMPLETADA CON ÉXITO          ")
    print("==================================================")
    print(f"Costo Mínimo Logrado f(x): {mejor_costo_global:.5f}\n")
    print("Dimensiones Óptimas del Canal (mm):")
    
    labels = ["wC_in", "hC_in", "wC_out", "hC_out", 
              "wA_in", "hA_in", "wA_out", "hA_out"]
    
    for label, val in zip(labels, mejor_global):
        print(f"  - {label:8s}: {val:.3f} mm")

if __name__ == "__main__":
    ejecutar_algoritmo_genetico()
