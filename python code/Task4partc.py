from qiskit import QuantumCircuit, transpile
from qiskit.quantum_info import Statevector
from qiskit_aer import AerSimulator
from qiskit.visualization import plot_histogram
import matplotlib.pyplot as plt

# --------------------------------
# STEP 1: Create a quantum circuit
# --------------------------------

# Create a circuit for statevector calculation
state_circuit = QuantumCircuit(1)

# Apply Hadamard gate
state_circuit.h(0)

# Calculate statevector
state = Statevector.from_instruction(state_circuit)

# Calculate theoretical probabilities
probabilities = state.probabilities()

print("STATEVECTOR:")
print(state)

print("\nTHEORETICAL MEASUREMENT PROBABILITIES:")
print("P(0):", probabilities[0])
print("P(1):", probabilities[1])

# --------------------------------
# STEP 2: Create a measurement circuit
# --------------------------------

qc = QuantumCircuit(1, 1)

# Apply Hadamard gate
qc.h(0)

# Measure qubit 0 and store result in classical bit 0
qc.measure(0, 0)

print("\nQUANTUM CIRCUIT:")
print(qc.draw())

# --------------------------------
# STEP 3: Initialize Qiskit Aer
# --------------------------------

simulator = AerSimulator()

# Compile the circuit for the simulator
compiled_circuit = transpile(qc, simulator)

# --------------------------------
# STEP 4: Execute with 1000 shots
# --------------------------------

result_1000 = simulator.run(
    compiled_circuit,
    shots=1000
).result()

counts_1000 = result_1000.get_counts()

print("\nRESULTS FOR 1000 SHOTS:")
print(counts_1000)

# Calculate observed percentages
total_1000 = sum(counts_1000.values())

print("Probability of 0:", counts_1000.get('0', 0) / total_1000)
print("Probability of 1:", counts_1000.get('1', 0) / total_1000)

# Display histogram
plot_histogram(counts_1000, title="Measurement Results - 1000 Shots")
plt.show()

# --------------------------------
# STEP 5: Execute with 10000 shots
# --------------------------------

result_10000 = simulator.run(
    compiled_circuit,
    shots=10000
).result()

counts_10000 = result_10000.get_counts()

print("\nRESULTS FOR 10000 SHOTS:")
print(counts_10000)

# Calculate observed percentages
total_10000 = sum(counts_10000.values())

print("Probability of 0:", counts_10000.get('0', 0) / total_10000)
print("Probability of 1:", counts_10000.get('1', 0) / total_10000)

# Display histogram
plot_histogram(counts_10000, title="Measurement Results - 10000 Shots")
plt.show()