import numpy as np
from scipy.stats import norm

class BlackScholes:
    @staticmethod
    def calculate(S: float, K: float, T: float, r: float, sigma: float, option_type: str = "call"):
        """
        Vectorized Black-Scholes implementation using Scipy/Numpy.
        """
        if T <= 0:
            T = 0.00001
            
        d1 = (np.log(S / K) + (r + 0.5 * sigma ** 2) * T) / (sigma * np.sqrt(T))
        d2 = d1 - sigma * np.sqrt(T)
        
        N_d1 = norm.cdf(d1)
        N_d2 = norm.cdf(d2)
        N_neg_d1 = norm.cdf(-d1)
        N_neg_d2 = norm.cdf(-d2)
        n_d1 = norm.pdf(d1)  # PDF for Gamma/Vega
        
        res = {}
        
        if option_type == "call":
            res["price"] = S * N_d1 - K * np.exp(-r * T) * N_d2
            res["delta"] = N_d1
            res["theta"] = (- (S * n_d1 * sigma) / (2 * np.sqrt(T)) - r * K * np.exp(-r * T) * N_d2) / 365.0
            res["rho"] = (K * T * np.exp(-r * T) * N_d2) / 100.0
        else:
            res["price"] = K * np.exp(-r * T) * N_neg_d2 - S * N_neg_d1
            res["delta"] = N_d1 - 1
            res["theta"] = (- (S * n_d1 * sigma) / (2 * np.sqrt(T)) + r * K * np.exp(-r * T) * N_neg_d2) / 365.0
            res["rho"] = (-K * T * np.exp(-r * T) * N_neg_d2) / 100.0

        # Gamma and Vega are the same for Call/Put
        res["gamma"] = n_d1 / (S * sigma * np.sqrt(T))
        res["vega"] = (S * np.sqrt(T) * n_d1) / 100.0
        
        return res