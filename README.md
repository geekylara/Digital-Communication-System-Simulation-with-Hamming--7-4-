# Digital Communication System Simulation over Noisy Channels Using Hamming (7,4) Error-Correcting Codes

## Abstract

Reliable data transmission is a fundamental requirement in modern digital communication systems, particularly in applications where information integrity is critical, such as emergency and disaster communication networks. This project presents a Python-based simulation of a digital communication system operating over an Additive White Gaussian Noise (AWGN) channel. The implementation evaluates the influence of channel noise on transmission quality through the Bit Error Rate (BER) metric and analyzes the effectiveness of the Hamming (7,4) error-correcting code in mitigating transmission errors.

The simulation provides a practical framework for studying the relationship between Signal-to-Noise Ratio (SNR) and communication reliability while illustrating the advantages of channel coding under different operating conditions.

---

## Objectives

The primary objectives of this project are:

- Simulate the transmission of digital information through a noisy communication channel.
- Analyze the influence of the Signal-to-Noise Ratio (SNR) on transmission performance.
- Compute the Bit Error Rate (BER) under varying channel conditions.
- Implement the Hamming (7,4) channel coding algorithm for error detection and correction.
- Compare communication performance with and without channel coding.
- Visualize simulation results using graphical analysis.

---

## Theoretical Background

The project models a baseband digital communication system using Binary Phase Shift Keying (BPSK) over an Additive White Gaussian Noise (AWGN) channel.

The following concepts are incorporated into the simulation:

- Digital signal representation
- Binary message encoding
- BPSK modulation
- Gaussian noise modeling
- Signal-to-Noise Ratio (SNR)
- Bit Error Rate (BER)
- Hamming (7,4) linear block code
- Single-bit error correction
- Performance evaluation of coded communication systems

---

## Project Structure

```
.
├── transmision_digital_canal_ruido.py
├── analisis_ber_vs_snr.py
├── analisis_hamming_vs_snr.py
└── simulacion_extrema_canal_ruido.py

```

---

## Module Description

### transmision_digital_canal_ruido.py

Simulates the transmission of a digital message through an AWGN channel. The script converts a text message into binary format, transmits the signal under noisy conditions, reconstructs the received message, computes the Bit Error Rate, and visualizes both transmitted and received signals.

### analisis_ber_vs_snr.py

Evaluates system performance over a range of Signal-to-Noise Ratio values. The simulation computes the BER for each SNR level and generates the corresponding BER vs. SNR performance curve.

### analisis_hamming_vs_snr.py

Implements the Hamming (7,4) encoding and decoding algorithms to evaluate the benefits of forward error correction. The module compares BER performance between uncoded and coded transmissions.

### simulacion_extrema_canal_ruido.py

Performs communication simulations under severe noise conditions, allowing the evaluation of Hamming coding performance in highly degraded communication channels.

---

## Methodology

The simulation follows the workflow below:

1. Generate a digital message.
2. Convert the message into its binary representation.
3. Encode the message using the Hamming (7,4) code (when applicable).
4. Represent binary data using BPSK signaling.
5. Transmit the signal through an AWGN channel.
6. Detect the received bits.
7. Decode the Hamming code and perform error correction.
8. Compute the Bit Error Rate.
9. Compare coded and uncoded system performance.
10. Visualize the obtained results.

---

## Software Requirements

- Python 3.10 or newer
- NumPy
- Matplotlib

Install the required dependencies using:

```bash
pip install numpy matplotlib
```

---

## Running the Simulations

Execute any of the available modules independently.

Example:

```bash
python analisis_hamming_vs_snr.py
```

or

```bash
python analisis_ber_vs_snr.py
```

Each script produces numerical results and graphical representations illustrating communication system performance.

---

## Results

The project generates several performance analyses, including:

- BER versus Signal-to-Noise Ratio (SNR)
- Comparison between coded and uncoded communication systems
- Performance under severe noise conditions
- Visualization of transmitted and received digital signals

The obtained results demonstrate the significant reduction in transmission errors achieved through the implementation of Hamming (7,4) channel coding.

---

## Applications

Although developed as an academic project, the implemented techniques are applicable to several real-world communication systems, including:

- Emergency communication networks
- Wireless sensor networks
- Satellite communications
- Digital radio systems
- Internet of Things (IoT)
- Telemetry systems
- Industrial communication networks

---

## Author

**David Ernesto Lara Barbosa**

Engineering Student

---

## License

This project is released under the MIT License.