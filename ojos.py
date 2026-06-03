import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# --- CONFIGURACIÓN SIMPLE (Tus medidas en cm) ---
distancia_ojos = 7.3   # Distancia entre centros de ojos
radio_ojo = 1.8        # Tamaño del contorno del ojo
holgura = 0.15         # Margen de error por juego mecánico (1.5 mm)

# Configuración de la ventana única
fig, ax = plt.subplots(figsize=(10, 5))
ax.set_xlim(-3, 11)
ax.set_ylim(-3, 3)
ax.set_aspect('equal')
ax.grid(True, linestyle='--', alpha=0.3)
ax.set_title("Prototipo Animatrónico: Vista Frontal Unificada (No Ideal)", fontsize=12, fontweight='bold')

# Dibujar los contornos fijos de los dos ojos (Izquierdo y Derecho)
t = np.linspace(0, 2*np.pi, 100)
ax.plot(radio_ojo * np.cos(t), radio_ojo * np.sin(t), 'k-', lw=2, alpha=0.4)
ax.plot(distancia_ojos + radio_ojo * np.cos(t), radio_ojo * np.sin(t), 'k-', lw=2, alpha=0.4)

# Elementos móviles en la pantalla
pupila_izq, = ax.plot([], [], 'o', markersize=20, color='royalblue')
pupila_der, = ax.plot([], [], 'o', markersize=20, color='royalblue')
parpado_sup_izq, = ax.plot([], [], '-', lw=4, color='indigo', label='Párpado Superior')
parpado_inf_izq, = ax.plot([], [], '-', lw=4, color='darkgreen', label='Párpado Inferior')
parpado_sup_der, = ax.plot([], [], '-', lw=4, color='indigo')
parpado_inf_der, = ax.plot([], [], '-', lw=4, color='darkgreen')

ax.legend([parpado_sup_izq, parpado_inf_izq], ['Párpado Sup.', 'Párpado Inf.'], loc='upper right')

# --- ANIMACIÓN DE MOVIMIENTO ---
angulos = np.linspace(0, 2*np.pi, 120)

def actualizar(i):
    angulo = angulos[i]
    
    # 1. DIRECCIÓN Y JUEGO MECÁNICO (No idealidad simple)
    # Si el coseno es positivo va a la derecha, si es negativo a la izquierda
    dir_x = 1 if np.cos(angulo) > 0 else -1
    dir_y = 1 if np.sin(angulo) > 0 else -1
    
    # Aplicamos el margen de error directamente como un desfase por el roce/juego
    error_x = holgura * dir_x
    error_y = holgura * dir_y
    
    # 2. CALCULAR POSICIÓN DE PUPILAS (Horizontal)
    pos_x_base = 0.8 * np.cos(angulo) + error_x
    pupila_izq.set_data([pos_x_base], [0])
    pupila_der.set_data([distancia_ojos + pos_x_base], [0])
    
    # 3. CALCULAR LÍNEAS DE LOS PÁRPADOS (Vertical)
    # Determina qué tan abiertos o cerrados están las líneas de los párpados
    alto_sup = 1.2 + 0.6 * np.sin(angulo) + error_y
    alto_inf = -1.2 - 0.4 * np.sin(angulo) - error_y
    
    # Generar las líneas rectas que representan el borde de tus piezas 3D
    x_rango = np.linspace(-radio_ojo, radio_ojo, 10)
    
    parpado_sup_izq.set_data(x_rango, np.full_like(x_rango, alto_sup))
    parpado_inf_izq.set_data(x_rango, np.full_like(x_rango, alto_inf))
    
    parpado_sup_der.set_data(distancia_ojos + x_rango, np.full_like(x_rango, alto_sup))
    parpado_inf_der.set_data(distancia_ojos + x_rango, np.full_like(x_rango, alto_inf))
    
    return pupila_izq, pupila_der, parpado_sup_izq, parpado_inf_izq, parpado_sup_der, parpado_inf_der

ani = FuncAnimation(fig, actualizar, frames=len(angulos), blit=True, interval=40)
plt.show()