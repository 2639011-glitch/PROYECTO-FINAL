import numpy as np  # Usamos NumPy para las operaciones matemáticas

# ==========================================
# 1. CONSTANTES FÍSICAS Y DE OPERACIÓN
# ==========================================
V_CELL = 0.4          # Voltaje de operación de la celda (Volts)
A_MEMBRANA = 25.0     # Área activa de la membrana (cm²)
U_IN_BASE = 0.824     # Velocidad base de entrada del gas (m/s)
RHO_GAS = 1.14        # Densidad del reactivo/gas (kg/m³)
MU_GAS = 1.8e-5       # Viscosidad dinámica del gas (Pa·s)
L_CANAL = 50.0        # Longitud total del canal (mm)
K_ESCALA = 1e5        # Factor de escala para la función objetivo

def calcular_hidrodinamica(w_in, h_in, w_out, h_out):
    """
    Calcula el área, velocidad de salida y caída de presión 
    para un canal cónico individual.
    """
    # Conversión de mm a metros
    w_in_m, h_in_m = w_in / 1000.0, h_in / 1000.0
    w_out_m, h_out_m = w_out / 1000.0, h_out / 1000.0
    L_m = L_CANAL / 1000.0

    # Áreas transversales de entrada y salida (m²)
    A_in = w_in_m * h_in_m
    A_out = w_out_m * h_out_m

    # Conservación de masa: aceleración por reducción de área
    u_out = U_IN_BASE * (A_in / A_out)
    u_prom = (U_IN_BASE + u_out) / 2.0

    # Perímetro y radio hidráulico promedio
    p_prom = (w_in_m + w_out_m) + (h_in_m + h_out_m)
    A_prom = (A_in + A_out) / 2.0
    Dh = (4.0 * A_prom) / p_prom  # Diámetro hidráulico (m)

    # Caída de presión aproximada por fricción en canal cónico (Pa)
    Re = (RHO_GAS * u_prom * Dh) / MU_GAS
    f_friccion = 64.0 / max(Re, 1.0)  # Flujo laminar
    delta_p = f_friccion * (L_m / Dh) * (0.5 * RHO_GAS * u_prom**2)

    return A_in, u_out, delta_p

def evaluar_aptitud(cromosoma):
    """
    Evalúa el vector de 8 variables y regresa el valor de f(x).
    Vector: [w_c_in, h_c_in, w_c_out, h_c_out, w_a_in, h_a_in, w_a_out, h_a_out]
    """
    w_cin, h_cin, w_cout, h_cout, w_ain, h_ain, w_aout, h_aout = cromosoma

    # Penalización 1: El canal no debe expandirse hacia la salida (h_out > h_in)
    if h_cout > h_cin or h_aout > h_ain:
        return 1e9  # Retorna un costo gigantesco (descarte automático)

    # Evaluación hidrodinámica de Cátodo y Ánodo
    A_cin, u_cout, dp_c = calcular_hidrodinamica(w_cin, h_cin, w_cout, h_cout)
    A_ain, u_aout, dp_a = calcular_hidrodinamica(w_ain, h_ain, w_aout, h_aout)

    # 1. Pérdida por bombeo total (E_con en Watts)
    E_con = (dp_c * U_IN_BASE * A_cin) + (dp_a * U_IN_BASE * A_ain)

    # 2. Estimación de densidad de corriente i_ave (A/cm²)
    factor_aceleracion = u_cout / U_IN_BASE
    i_ave = 1.2 * (1.0 + 0.15 * np.log(factor_aceleracion))

    # 3. Potencia eléctrica total (E_cell en Watts)
    E_cell = V_CELL * i_ave * A_MEMBRANA

    # 4. Ecuación Objetivo f(x)
    f_val = K_ESCALA * (E_con / E_cell)

    return f_val

# ==========================================
# BLOQUE DE IMPRESIÓN / PRUEBA EN CONSOLA
# ==========================================
if __name__ == "__main__":
    print("==========================================")
    print("      PRUEBA DEL MÓDULO FÍSICO (PEMFC)    ")
    print("==========================================")
    
    # 1. Canal recto convencional (1.0 mm x 1.0 mm)
    canal_recto = [1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0]
    costo_recto = evaluar_aptitud(canal_recto)
    print(f" Canal Recto Tradicional  -> Costo f(x): {costo_recto:.5f}")

    # 2. Canal cónico propuesto (Entrada 1.0x1.0 mm, Salida 1.4x0.7 mm)
    canal_conico = [1.0, 1.0, 1.4, 0.7, 1.0, 1.0, 1.4, 0.7]
    costo_conico = evaluar_aptitud(canal_conico)
    print(f" Canal Cónico Propuesto  -> Costo f(x): {costo_conico:.5f}")
    
    print("------------------------------------------")
    print("¡Módulo físico ejecutado con éxito!\n")

