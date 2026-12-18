import numpy as np
alpha = 1/np.sqrt(3)
beta = np.sqrt(2/3)
psi = np.array([alpha, beta], dtype=complex)
normalization = np.sum(np.abs(psi)**2)
P0=np.abs(psi[0])**2 
P1=np.abs(psi[1])**2
print("Calulating......")
print("................")
print("Alpha:", alpha)
print("\nBeta:", beta)
print("\nNormalization:", normalization)
if np.isclose(normalization, 1.0):
    print("\nThe state is normalized.")
else:
    print("\nThe state is not normalized.")

print("psi:", psi)
print("\nProbability of measuring |0>:", P0)
print("\nProbability of measuring |1>:", P1)
print("P(0):",P0*100,"%")
print("P(1):",P1*100,"%")
