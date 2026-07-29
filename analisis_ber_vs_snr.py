import numpy as np
import matplotlib.pyplot as plt

# ============================
# Simulación de BER vs SNR
# Proyecto: Comunicación en emergencias y desastres
# Autor: David Ernesto Lara Barbosa
# ============================

# 1. Mensaje original
mensaje = "SOS EMERGENCIA"
bits = ''.join(format(ord(c), '08b') for c in mensaje)
bits_tx = np.array([1 if b == '1' else -1 for b in bits])  # señal transmitida

# 2. Definir niveles de SNR en decibelios
snr_db = np.arange(0, 21, 2)  # de 0 a 20 dB, paso 2
ber = []  # lista para guardar la tasa de error

# 3. Simular transmisión para cada SNR
for snr in snr_db:
    # Convertir SNR de dB a potencia lineal
    snr_linear = 10 ** (snr / 10)
    
    # Calcular potencia de la señal y del ruido
    potencia_senal = np.mean(bits_tx ** 2)
    potencia_ruido = potencia_senal / snr_linear
    
    # Generar ruido gaussiano
    ruido = np.random.normal(0, np.sqrt(potencia_ruido), len(bits_tx))
    
    # Señal recibida con ruido
    bits_rx = bits_tx + ruido
    
    # Decodificación
    bits_recibidos = ''.join(['1' if b > 0 else '0' for b in bits_rx])
    
    # Calcular BER
    errores = sum(a != b for a, b in zip(bits, bits_recibidos))
    ber_actual = errores / len(bits)
    ber.append(ber_actual)

# 4. Graficar BER vs SNR
plt.figure(figsize=(8,5))
plt.semilogy(snr_db, ber, marker='o', color='red')
plt.title("Relación SNR vs Tasa de Error de Bits (BER)")
plt.xlabel("SNR (dB)")
plt.ylabel("BER (escala logarítmica)")
plt.grid(True, which="both")
plt.show()

# 5. Mostrar resultados numéricos
print("=== Resultados ===")
for snr, b in zip(snr_db, ber):
    print(f"SNR: {snr} dB -> BER: {b:.5f}")
