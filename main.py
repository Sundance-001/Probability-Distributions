import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import uniform, norm, expon, binom, poisson
import os

save_folder = 'plots'
os.makedirs(save_folder, exist_ok= True)
save_path = os.path.join(save_folder, 'uniform dist.png')
# uniform distribution 

x = np.linspace(0, 1,1000)
y = uniform.pdf(x, loc=0, scale=1)
plt.plot(x, y, label='Uniform Distribution', color='blue')
plt.title('Uniform Distribution PDF')
plt.xlabel('x')
plt.ylabel('Probability Density')
plt.grid(True)
plt.legend()
plt.show()
plt.savefig(save_path)

""" Normal / Gausssian"""
mu, sigma = 0,1
n = 1000
sample = np.random.normal(mu, sigma, n)
#plot hist
plt.hist(sample, bins = 50, density= True, alpha = 0.6, color= 'blue', edgecolor = 'black')
plt.title('Gaussian Distributions')
plt.xlabel('Value')
plt.ylabel('Density')
plt.legend()
# theoretical
x = np.linspace(-4, 4, 200) 
plt.plot(x, norm.pdf(x, mu, sigma), "r--", lw =2, label ="theoretical PDF")

""" Poisson Distribution"""
plt.figure(figsize=(10,6))
lam  =3
samples = np.random.poisson(lam, n)
plt.hist(samples, bins= np.arange(0,15)-0.5, density =True, alpha = 0.6, color = 'cyan', edgecolor= 'black')
plt.title('Poisson Distribution')
plt.xlabel('Number of events')
plt.ylabel('Probability')
x= np.arange(0, 15)
plt.plot(x, poisson.pmf(x, lam), "ro--", lw = 2, label = "Theoretical PMF")
plt.legend()
plt.show()

""" Binomial Distribution"""
n, p = 10, 0.5
samples = np.random.binomial(n,p, 100000)
plt.hist(samples, bins = np.arange(n+2)-0.5, density = True,alpha = 0.6, color = 'purple', edgecolor = 'black')
 # theoretical
x = np.arange(0, n+1)
plt.plot(x, binom.pmf(x, n, p), "ro--", lw =2, label = "Theoretical PMF")
plt.title("Binomial Distribution")
plt.xlabel('Number of Sucesses')
plt.ylabel('Probabilty')
plt.legend()

 
 















