import numpy as np

N = 2 #maximum oscillator level
mat_size = 2 * (N + 1) #matrix size, (N+1) x (N+1)
g = 1 #Placeholder value for lambda/omega. Must be numerical so that eigenvalues can be calculated.

H = np.zeros((mat_size, mat_size)) #Matrix of 0's, to be appended
for n in range(N-1): #n = variable oscillator level, from 0 to N
    H[2*n, 2*n] = n + 0.5 #|n,e> state
    H[2*n + 1, 2*n +1] = n - 0.5 #|n,g>state


for n in range(N): #Off diagonal entries
    coupling = g * np.sqrt(n+1) 
    
    H[2*n, 2*(n+1) +1] = coupling 
    H[2*(n+1) + 1, 2*n] = coupling
    
    H[2*n + 1, 2*(n + 1)] = coupling
    H[2*(n+1), 2*n + 1] = coupling

for n in range(N + 1):  #Main diagonal entries
    H[2*n,     2*n]     = n + 0.5  # |n,e> 
    H[2*n + 1, 2*n + 1] = n - 0.5  # |n,g>
    
print(H) #Print matrix
print('Eigenvalues', np.linalg.eigvalsh(H)) #Calculate eigenvalues
