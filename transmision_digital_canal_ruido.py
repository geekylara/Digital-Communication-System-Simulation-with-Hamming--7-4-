# === SIMULACIÓN DE COMUNICACIÓN DIGITAL EN UN CANAL CON RUIDO ===
# Proyecto: Comunicación en emergencias y desastres
# Autor: David Lara
# Lenguaje: Python 3
# Librerías necesarias: numpy, matplotlib

import numpy as np
import matplotlib.pyplot as plt

# === 1. Mensaje original ===
# Definimos un mensaje de texto que será transmitido digitalmente
mensaje = "SOS EMERGENCIA"

# Convertimos el mensaje a binario (ASCII)
bits_original = ''.join(format(ord(c), '08b') for c in mensaje)
print("Mensaje original:", mensaje)
print("Bits transmitidos:", bits_original)

# === 2. Representación digital de la señal ===
# Creamos una señal binaria (1 -> +1V, 0 -> -1V)
senal_tx = np.array([1 if b == '1' else -1 for b in bits_original])

# === 3. Transmisión por un canal ideal ===
# En canal ideal no hay ruido, así que la señal recibida es igual
senal_ideal = senal_tx.copy()

# === 4. Canal con ruido (AWGN) ===
# Se añade ruido gaussiano (simula interferencias)
ruido = np.random.normal(0, 0.5, len(senal_tx))  # media=0, desviación=0.5
senal_ruidosa = senal_tx + ruido

# === 5. Detección en el receptor ===
# Si el valor > 0, se interpreta como 1; si < 0, como 0
bits_recibidos = ''.join(['1' if s > 0 else '0' for s in senal_ruidosa])

# === 6. Cálculo de la Tasa de Error de Bits (BER) ===
errores = sum(a != b for a, b in zip(bits_original, bits_recibidos))
BER = errores / len(bits_original)

print(f"\nBits recibidos: {bits_recibidos}")
print(f"Errores: {errores} de {len(bits_original)} bits")
print(f"Tasa de error (BER): {BER:.4f}")

# === 7. Gráficas para comparar ===
plt.figure(figsize=(12,5))

# Señal transmitida
plt.subplot(2,1,1)
plt.title("Señal transmitida (canal ideal)")
plt.plot(senal_ideal[:200], 'b')
plt.ylim(-1.5, 1.5)
plt.xlabel("Tiempo")
plt.ylabel("Amplitud")

# Señal recibida con ruido
plt.subplot(2,1,2)
plt.title("Señal recibida (canal con ruido)")
plt.plot(senal_ruidosa[:200], 'r')
plt.ylim(-2, 2)
plt.xlabel("Tiempo")
plt.ylabel("Amplitud")

plt.tight_layout()
plt.show()
