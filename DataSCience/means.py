import numpy as np

# Define experiment data matrix and normalize custom weights along the row axis
data=np.array([[10,20,30],[20,30,40],[30,40,50]])
weights = np.array([1,2,1])
weights = weights/weights.sum()
# Compute weighted arithmetic, harmonic, and geometric means for each row (axis=1)
arithmetic = np.average(data,axis=1,weights=weights)
harmonic=1/np.sum(weights/data,axis=1)
geometric=np.exp(np.sum(weights*np.log(data),axis=1))
print("Arithmetic:",arithmetic)
print("Harmonic:",harmonic)
print("Geometric:",geometric)
