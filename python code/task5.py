import pennylane as qml

# --------------------------------
# STEP 1: Create a quantum device
# --------------------------------

dev = qml.device("default.qubit", wires=1)

print("Quantum Device:")
print(dev)

# --------------------------------
# STEP 2: Define quantum function
# --------------------------------

def quantum_circuit():
    qml.Hadamard(wires=0)

# --------------------------------
# STEP 3: Create a QNode for statevector
# --------------------------------

@qml.qnode(dev)
def state_circuit():
    quantum_circuit()
    return qml.state()

# --------------------------------
# STEP 4: Display statevector
# --------------------------------

state = state_circuit()

print("\nFinal Statevector:")
print(state)

# --------------------------------
# STEP 5: Create a QNode for probabilities
# --------------------------------

@qml.qnode(dev)
def probability_circuit():
    quantum_circuit()
    return qml.probs(wires=0)

probabilities = probability_circuit()

print("\nMeasurement Probabilities:")
print(probabilities)

# --------------------------------
# STEP 6: Display quantum circuit
# --------------------------------

print("\nQuantum Circuit Diagram:")
print(qml.draw(state_circuit)())