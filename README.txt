# Optimización de Canales de Flujo Cónicos en Celdas de Combustible PEMFC mediante Algoritmos Genéticos

Este repositorio contiene la implementación computacional en Python para la optimización geométrica de placas bipolares en celdas de combustible de membrana de intercambio protónico (PEMFC). Mediante la integración de principios de hidrodinámica de fluidos y un Algoritmo Genético (AG), el programa determina las dimensiones geométricas óptimas de entrada y salida para canales cónicos convergentes, mejorando la densidad de potencia y reduciendo el consumo por bombeo.

---

## 📌 Estructura del Repositorio

El proyecto se compone de dos módulos principales desarrollados en Python:

* `modulo_fisico.py`: Módulo físico e hidrodinámico. Calcula la caída de presión (Δp), la velocidad de salida del gas reactivo (u_out), la densidad de corriente estimada (i_ave) y evalúa la función objetivo de aptitud o costo f(x).
* `algoritmo_genetico.py`: Motor de búsqueda evolutiva. Inicializa una población de 40 geometrías candidatas y ejecuta 50 generaciones aplicando Selección por Torneo, Cruza Aritmética, Mutación Gaussiana y Elitismo.

---

## 🛠️ Requisitos e Instalación

### Prerrequisitos
* Python 3.8 o superior.
* Librería `numpy`.

### Instalación de Dependencias
Abre tu terminal o consola de comandos (PowerShell / CMD) y ejecuta:

```bash
pip install numpy
```

*Nota para Windows:* Si el comando `pip` presenta alguna advertencia de ruta en la consola, puedes utilizar:
```bash
python -m pip install numpy
```

---

## 🚀 Instrucciones de Ejecución

1. **Prueba del Módulo Físico:**
   Para verificar la evaluación hidrodinámica y comparar un canal recto tradicional contra uno cónico propuesto, ejecuta:
   ```bash
   python modulo_fisico.py
   ```

2. **Ejecución del Algoritmo Genético:**
   Para correr el ciclo de optimización evolutiva completo (50 generaciones) y obtener la geometría óptima, ejecuta:
   ```bash
   python algoritmo_genetico.py
   ```

---

## 📊 Resultados y Geometría Óptima Obtenida

Tras evaluar 2,000 combinaciones geométricas a lo largo de 50 generaciones, el algoritmo redujo el costo de desempeño f(x) de **0.44495** (Generación 1) a un mínimo global de **0.10594** (Generación 50), representando una **mejora del 25.4%** en comparación con el canal recto tradicional (f(x) = 0.14210).

### Dimensiones Finales para Maquinado CNC (en mm):
* **Cátodo:**
  * Sección de Entrada: Ancho `wC_in = 0.500 mm`, Profundidad `hC_in = 0.917 mm`
  * Sección de Salida: Ancho `wC_out = 2.000 mm`, Profundidad `hC_out = 0.916 mm`
* **Ánodo:**
  * Sección de Entrada: Ancho `wA_in = 0.500 mm`, Profundidad `hA_in = 0.888 mm`
  * Sección de Salida: Ancho `wA_out = 1.998 mm`, Profundidad `hA_out = 0.885 mm`
* **Longitud nominal del canal:** `50.00 mm`
* **Herramienta de maquinado sugerida:** Micro-fresa plana de carburo de `0.50 mm` (1/64").

---

## 📖 Referencias Bibliográficas (APA 7.ª ed.)

* Gadissa, E., & Teshome, A. (2018). Estimation of open channel flow parameters by using genetic algorithm. *Open Journal of Optimization*, 7(3), 51–64. https://doi.org/10.4236/ojop.2018.73003
* Li, X., Ke, Y., Yuan, W., Wang, C., Lin, Z., Tang, Y., Ding, X., Lu, L., & Zhou, F. (2024). Optimization of tapered flow channels with variable cross-sections for proton exchange membrane fuel cells based on improved genetic algorithm. *SSRN Electronic Journal*. https://doi.org/10.2139/ssrn.4691468
* Yang, X.-S. (2014). *Nature-inspired optimization algorithms*. Elsevier. https://doi.org/10.1016/B978-0-12-416743-8.00001-4
