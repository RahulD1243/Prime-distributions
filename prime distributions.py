import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit
"""
Sieve of Erasthothenes

Generate a set of numbers up to N, and progressively remove numbers which are composites (decomposed into prime factors)
until all numbers checked, leaving behind only primes.
"""

def sieve(N : int, log_scale : bool = True, debugging : bool = False):
    """
    Takes as input N, an integer that bounds the region strictly between 1 and N
    at which primes are to be generated.
    """

    range_numbers : np.ndarray = np.linspace(start=2,stop=N, num=N-1)
    list_only_primes : list = []
    for number in range_numbers:
        if is_composite(number, debugging):
            #print(f"{number} is a composite number")
            list_only_primes.append(np.nan)
        else:
            #print(f"{number} is not a composite and is hence prime")
            list_only_primes.append(number)

    list_only_primes = np.asarray(list_only_primes)
    mask_is_non_nan = ~np.isnan(list_only_primes)

    #print(type(mask_is_non_nan))

    list_primes_mask = list_only_primes[mask_is_non_nan]
    range_numbers_mask = range_numbers[mask_is_non_nan]

    prime_difference_list : list = []
    for i in range(len(list_primes_mask)-1):
        prime_difference = list_primes_mask[i+1] - list_primes_mask[i]
        prime_difference_list.append(prime_difference)


    param, param_cov = curve_fit(second_order_poly, range_numbers_mask, list_primes_mask)

    print("Polynomial coefficients")
    print(param)
    print("covariance of coefficients")
    print(param_cov)


    fig, ax = plt.subplots(1,2)
    ax[0].scatter(range_numbers, list_only_primes, color="grey", marker="x", s=5, label="Primes found using sieve of erasthones")
    ax[1].scatter(range_numbers_mask[:-1], prime_difference_list, label="Prime differences plotted")
    
    #ax.plot(range_numbers, second_order_poly(range_numbers, *param), color="red", marker="x", label="Polynomial approx")
    #ax.annotate(f"Fitted polynomial parameter values: {param}", xy=(0.4,0.4), xycoords="figure fraction", size=8) 
    for i in range(2):
        ax[i].legend()
    if log_scale:
        ax[0].loglog()
    ax[0].set_xlabel("Integers N")
    ax[0].set_ylabel("Prime integers")

    ax[1].set_xlabel("Prime Integers N")
    ax[1].set_ylabel("Gap to the next consecutive prime")
    fig.tight_layout()
    plt.show()

    return list_only_primes

def is_composite(n : int, debugging : bool = False):
    if n <= 1:          # n = 1 -> not prime
        return False
    if n <= 3:          # n = 2/3 -> not prime
        return False

    if (n % 2 == 0 or n % 3 == 0): # All divisors of 2 and 3 check (even/odd)
        return True

    if debugging:
        i = 5 # Wiped out 2-4 numbers, now to check 5 and above
        while (i**2 <= n): # Check integers up to sqrt(N) for prime 
            if (n % i == 0 or n % (i + 2) == 0):
                print("Found a number that divides into N or a number + 2 that divides into N")
                return True
            i = i + 6
        print(f"{n} not a composite integer")
        return False


    
    i = 5 # Wiped out 2-4 numbers, now to check 5 and above
    while (i**2 <= n): # Check integers up to sqrt(N) for prime 
            if (n % i == 0 or n % (i + 2) == 0):
                return True
            i = i + 6
    return False


def second_order_poly(x, a,b,c):
    return a * x**2 + b * x + c


list_primes = sieve(10000, log_scale=False, debugging = False)
print(list_primes)
    
    
        

