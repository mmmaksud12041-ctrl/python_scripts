# Import NumPy for binned histogram counts and Matplotlib for plotting
import numpy as np
import matplotlib.pyplot as plt

# Define 15 employee ages and custom bin edges
ages=np.array([22,25,28,30,31,25,27,35,40,42,29,33,36,45,50])
bins=[20,25,30,35,40,45,50,55]
# Compute bin frequencies and bin edges without plotting yet
frequency,edges = np.histogram(ages,bins=bins)
# Print frequency count for each bin interval
for i in range(len(frequency)):
    print(edges[i],"-",edges[i+1],":",frequency[i])
# Plot histogram with labeled axes and display the figure
plt.hist(ages,bins=bins,edgecolor = "blacK")
plt.xlabel("Age")
plt.ylabel("Frequency")
plt.title("Employee Age Histogram")
plt.show()
