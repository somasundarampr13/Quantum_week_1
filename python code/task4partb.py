from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector
gates = {
    "X Gate": "x",
    "Y Gate": "y",
    "Z Gate": "z",
    "Hadamard Gate": "h"
}
for gate_name, gate_operation in gates.items():


    qc = QuantumCircuit(1)

   
    if gate_operation == "x":
        qc.x(0)

    elif gate_operation == "y":
        qc.y(0)

    elif gate_operation == "z":
        qc.z(0)

    elif gate_operation == "h":
        qc.h(0)

   
    state = Statevector.from_instruction(qc)

   
    probabilities = state.probabilities()

   
    print("\n", gate_name)
    print("----------------------")

    print("Quantum Circuit:")
    print(qc.draw())

    print("Statevector:")
    print(state)

    print("Measurement Probabilities:")
    print(probabilities)