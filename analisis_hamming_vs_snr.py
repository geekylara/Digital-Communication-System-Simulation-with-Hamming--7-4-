import numpy as np
import matplotlib.pyplot as plt

# ============================
# Proyecto: Comunicación en emergencias y desastres
# Avance 5 - Codificación y decodificación de canal (Hamming)
# Autor: David Ernesto Lara Barbosa
# ============================

# ----- Funciones auxiliares -----

def generar_mensaje(texto):
    """Convierte un texto en una secuencia binaria (string de bits)."""
    return ''.join(format(ord(c), '08b') for c in texto)

def hamming74_encode(bits):
    """Codifica una cadena de bits usando el código Hamming (7,4)."""
    encoded = []
    for i in range(0, len(bits), 4):
        data = [int(b) for b in bits[i:i+4]]
        if len(data) < 4:
            data += [0] * (4 - len(data))  # completar si faltan bits
        d1, d2, d3, d4 = data
        # Bits de paridad
        p1 = (d1 + d2 + d4) % 2
        p2 = (d1 + d3 + d4) % 2
        p3 = (d2 + d3 + d4) % 2
        # Orden: p1, p2, d1, p3, d2, d3, d4
        encoded.extend([p1, p2, d1, p3, d2, d3, d4])
    return np.array(encoded)

def hamming74_decode(bits):
    """Decodifica una secuencia Hamming (7,4), corrigiendo errores simples."""
    decoded = []
    for i in range(0, len(bits), 7):
        block = [int(b) for b in bits[i:i+7]]
        if len(block) < 7:
            continue
        p1, p2, d1, p3, d2, d3, d4 = block
        # Verificación de paridades
        c1 = (p1 + d1 + d2 + d4) % 2
        c2 = (p2 + d1 + d3 + d4) % 2
        c3 = (p3 + d2 + d3 + d4) % 2
        error_pos = c1 + (c2 << 1) + (c3 << 2)
        # Corrección de un bit erróneo
        if error_pos != 0 and error_pos <= 7:
            block[error_pos - 1] ^= 1
        # Extraer bits de datos corregidos
        decoded.extend([block[2], block[4], block[5], block[6]])
    return np.array(decoded)

def transmitir(bits_tx, snr_db):
    """Simula la transmisión de bits binarios en un canal con ruido."""
    bits_tx = np.array([1 if b == 1 else -1 for b in bits_tx])
    snr_linear = 10 ** (snr_db / 10)
    potencia_senal = np.mean(bits_tx ** 2)
    potencia_ruido = potencia_senal / snr_linear
    ruido = np.random.normal(0, np.sqrt(potencia_ruido), len(bits_tx))
    bits_rx = bits_tx + ruido
    bits_rx = np.array([1 if b > 0 else 0 for b in bits_rx])
    return bits_rx

def calcular_ber(bits_original, bits_recibidos):
    errores = sum(a != b for a, b in zip(bits_original, bits_recibidos))
    return errores / len(bits_original)


# ----- Simulación -----

mensaje = "SOS EMERGENCIA"
bits_original = [int(b) for b in generar_mensaje(mensaje)]
snr_db = np.arange(0, 13, 2)  # niveles de SNR
ber_sin = []
ber_con = []

for snr in snr_db:
    # Sin codificación
    rx_sin = transmitir(bits_original, snr)
    ber_sin.append(calcular_ber(bits_original, rx_sin))
    
    # Con codificación Hamming
    bits_cod = hamming74_encode(bits_original)
    rx_cod = transmitir(bits_cod, snr)
    bits_dec = hamming74_decode(rx_cod)
    # Ajustar longitud
    bits_dec = bits_dec[:len(bits_original)]
    ber_con.append(calcular_ber(bits_original, bits_dec))

# ----- Resultados -----
plt.figure(figsize=(8,5))
plt.semilogy(snr_db, ber_sin, 'r-o', label="Sin codificación")
plt.semilogy(snr_db, ber_con, 'g-s', label="Con codificación Hamming (7,4)")
plt.title("Comparación de BER con y sin Codificación Hamming")
plt.xlabel("SNR (dB)")
plt.ylabel("Tasa de Error de Bits (BER)")
plt.grid(True, which="both")
plt.legend()
plt.show()

# ----- Imprimir tabla de resultados -----
print("=== Resultados de BER ===")
for s, b1, b2 in zip(snr_db, ber_sin, ber_con):
    print(f"SNR {s:2d} dB -> Sin codificación: {b1:.5f} | Con Hamming: {b2:.5f}")
