from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector

qc = QuantumCircuit(1)

qc.h(0)

state = Statevector.from_instruction(qc)

probabilities = state.probabilities()


print("Quantum Circuit:")
print(qc.draw())

print("\nStatevector:")
print(state)

print("\nMeasurement Probabilities:")
print(probabilities)