import math

def poisson_pmf_cdf(lam: float, k: int) -> dict:
    """
    Returns a dictionary with pmf and cdf.
    """
    # Write code here
    pmf = 0
    
    pmf = (pow(math.e, -lam) * pow(lam, k)) / math.factorial(k)

    cdf = pmf
    
    for i in range(k):
        cdf += (pow(math.e, -lam) * pow(lam, i)) / math.factorial(i)

    return {"pmf": pmf, "cdf": cdf}
    
    