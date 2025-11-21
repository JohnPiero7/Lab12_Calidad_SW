# calculadora_bonos.py
import datetime

# --- Bloque 1: Duplicación de código (Lógica de Asignación de Bono Base) ---
def obtener_bono_base_por_categoria(categoria):
    """Asigna un bono base según la categoría de rendimiento."""
    if categoria == "A":
        return 1500  # Bono Alto
    elif categoria == "B":
        return 800   # Bono Medio
    elif categoria == "C":
        return 300   # Bono Bajo
    else:
        return 0

# --- Bloque 2: Alta Complejidad Ciclomática ---
def calcular_bono_empleado(categoria, anos_servicio, tiene_certificacion, es_gerente):
    """
    Calcula el monto total del bono.
    Tiene alta complejidad debido a múltiples condiciones anidadas.
    """
    bono_final = 0
    
    # Lógica de asignación del bono base (Duplicación con Bloque 1)
    if categoria == "A":
        bono_base = 1500
    elif categoria == "B":
        bono_base = 800
    elif categoria == "C":
        bono_base = 300
    else:
        bono_base = 0

    bono_final += bono_base

    # Múltiples condiciones que incrementan la Complejidad Ciclomática
    if es_gerente:
        bono_final *= 1.25  # 25% extra para gerentes
    
    if anos_servicio >= 5:
        bono_final += 300
        if anos_servicio >= 10:
            bono_final += 500
    elif anos_servicio >= 2:
        bono_final += 100
        
    if tiene_certificacion:
        bono_final += 200

    if datetime.datetime.now().month == 12: # Bono navideño
        bono_final += 50
        
    return bono_final

# --- Ejemplo de Uso ---
print(f"Bono para Empleado A (Gerente, 12 años, con certificación): {calcular_bono_empleado('A', 12, True, True)}")
print(f"Bono para Empleado C (Junior, 1 año, sin certificación): {calcular_bono_empleado('C', 1, False, False)}")
