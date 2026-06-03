import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# --- DATOS REALES DEL PROTOTIPO (en cm y gramos) ---
# Párpado Inferior
inf_L1 = 5.1   # Distancia fija entre ejes
inf_L2 = 1.1   # Brazo del servo
inf_L3 = 4.9   # Varilla acopladora
inf_L4 = 1.8   # Eslabón del párpado

# Párpado Superior
sup_L1 = 4.2   # Distancia fija entre ejes
sup_L2 = 1.1   # Brazo del servo
sup_L3 = 1.2   # Varilla acopladora
sup_L4 = 3.6   # Eslabón del párpado

# Parámetro No Ideal: Margen de error por juego mecánico (en cm)
holgura = 0.1  # 1 mm de juego en los agujeros de las uniones

# --- FUNCIÓN GEOMÉTRICA DE 4 BARRAS ---
def resolver_4_barras(l1, l2, l3, l4, theta2, direccion):
    """Calcula la posición del párpado (L4) en base al ángulo del servo (L2)"""
    # Aplicar la no idealidad: La longitud efectiva cambia según si el servo empuja o jala
    l3_real = l3 - holgura if direccion > 0 else l3 + holgura
    
    # Origen del servo en (0,0)
    x_A = 0.0
    y_A = 0.0
    
    # Extremo del brazo del servo (Punto B)
    x_B = l2 * np.cos(theta2)
    y_B = l2 * np.sin(theta2)
    
    # Posición del pivote fijo del párpado (Punto D colocado sobre el eje X)
    x_D = l1
    y_D = 0.0
    
    # Distancia diagonal desde B hasta D
    S_x = x_D - x_B
    S_y = y_D - y_B
    S = np.sqrt(S_x**2 + S_y**2)
    
    # Validación geométrica por si las barras no cierran
    if S > (l3_real + l4) or S < abs(l3_real - l4):
        return None  # Posición mecánicamente imposible
        
    # Ángulos internos usando ley de cosenos
    alfa = np.arccos((l3_real**2 - l4**2 - S**2) / (-2.0 * l4 * S))
    beta = np.arctan2(S_y, S_x)
    
    theta4 = beta + alfa
    
    # Extremo del párpado (Punto C)
    x_C = x_D + l4 * np.cos(theta4)
    y_C = y_D + l4 * np.sin(theta4)
    
    return [x_A, x_B, x_C, x_D], [y_A, y_B, y_C, y_D]

# --- CONFIGURACIÓN DE LA VENTANA GRÁFICA ---
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 5))
fig.suptitle("Simulación No Ideal del Mecanismo de Párpados Animatrónicos", fontsize=14, fontweight='bold')

for ax, titulo, xlim, ylim in zip([ax1, ax2], 
                                  ["Párpado Superior (Real)", "Párpado Inferior (Real)"],
                                  [[-2, 6], [-2, 7]], [[-3, 5], [-3, 4]]):
    ax.set_title(titulo)
    ax.set_xlim(xlim)
    ax.set_ylim(ylim)
    ax.set_aspect('equal')
    ax.grid(True, linestyle='--', alpha=0.5)

# Elementos gráficos para dibujar las barras
linea_sup, = ax1.plot([], [], 'o-', lw=3, color='indigo', markersize=6, label='Eslabones Reales')
linea_inf, = ax2.plot([], [], 'o-', lw=3, color='darkgreen', markersize=6, label='Eslabones Reales')
ax1.legend(); ax2.legend()

# --- PREPARACIÓN DE LOS FOTOGRAMAS (Movimiento del Servo) ---
# El servo se mueve en un rango de 30 a 120 grados para abrir/cerrar
angulos_ida = np.linspace(np.radians(30), np.radians(120), 45)
angulos_vuelta = np.linspace(np.radians(120), np.radians(30), 45)

fotogramas = []
for a in angulos_ida: fotogramas.append((a, 1))      # 1 = Empujando (Abre)
for a in angulos_vuelta: fotogramas.append((a, -1))  # -1 = Jalando (Cierra)

# --- BUCLE PRINCIPAL DE ANIMACIÓN ---
def actualizar(frame):
    theta2, direccion = frame
    
    # 1. Resolver Mecanismo Superior
    res_sup = resolver_4_barras(sup_L1, sup_L2, sup_L3, sup_L4, theta2, direccion)
    if res_sup:
        linea_sup.set_data(res_sup[0], res_sup[1])
        
    # 2. Resolver Mecanismo Inferior
    res_inf = resolver_4_barras(inf_L1, inf_L2, inf_L3, inf_L4, theta2, -direccion) # Dirección inversa para contraposición
    if res_inf:
        linea_inf.set_data(res_inf[0], res_inf[1])
        
    return linea_sup, linea_inf

ani = FuncAnimation(fig, actualizar, frames=fotogramas, blit=True, interval=40, repeat=True)
plt.show()