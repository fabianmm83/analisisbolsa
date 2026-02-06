"""
Black-Scholes Model - Implementación básica
Fecha: 5-Feb-2026
"""
import numpy as np
from scipy.stats import norm
import pandas as pd

class BlackScholes:
    """Modelo Black-Scholes para valuación de opciones"""
    
    @staticmethod
    def price(S, K, T, r, sigma, option_type="call"):
        """
        Calcular precio de opción
        
        Parameters:
        -----------
        S : float - Precio spot del activo
        K : float - Precio de ejercicio (strike)
        T : float - Tiempo a expiración (en años)
        r : float - Tasa libre de riesgo (anual)
        sigma : float - Volatilidad (anual)
        option_type : str - "call" o "put"
        
        Returns:
        --------
        float - Precio de la opción
        """
        d1 = (np.log(S / K) + (r + 0.5 * sigma**2) * T) / (sigma * np.sqrt(T))
        d2 = d1 - sigma * np.sqrt(T)
        
        if option_type.lower() == "call":
            price = S * norm.cdf(d1) - K * np.exp(-r * T) * norm.cdf(d2)
        else:  # put
            price = K * np.exp(-r * T) * norm.cdf(-d2) - S * norm.cdf(-d1)
        
        return price
    
    @staticmethod
    def greeks(S, K, T, r, sigma, option_type="call"):
        """Calcular griegas de la opción"""
        d1 = (np.log(S / K) + (r + 0.5 * sigma**2) * T) / (sigma * np.sqrt(T))
        d2 = d1 - sigma * np.sqrt(T)
        
        # Delta
        delta = norm.cdf(d1) if option_type == "call" else norm.cdf(d1) - 1
        
        # Gamma (igual para call y put)
        gamma = norm.pdf(d1) / (S * sigma * np.sqrt(T))
        
        # Vega (igual para call y put)
        vega = S * norm.pdf(d1) * np.sqrt(T)
        
        # Theta (por día)
        if option_type == "call":
            theta_call = - (S * norm.pdf(d1) * sigma) / (2 * np.sqrt(T)) - r * K * np.exp(-r * T) * norm.cdf(d2)
            theta = theta_call / 365
        else:
            theta_put = - (S * norm.pdf(d1) * sigma) / (2 * np.sqrt(T)) + r * K * np.exp(-r * T) * norm.cdf(-d2)
            theta = theta_put / 365
        
        # Rho
        rho = K * T * np.exp(-r * T) * norm.cdf(d2) if option_type == "call" else -K * T * np.exp(-r * T) * norm.cdf(-d2)
        
        return {
            "delta": delta,
            "gamma": gamma,
            "vega": vega,
            "theta": theta,  # Por día
            "rho": rho
        }

# Ejemplo de uso
if __name__ == "__main__":
    bs = BlackScholes()
    
    # Parámetros de ejemplo
    S = 100  # Precio spot
    K = 105  # Strike
    T = 0.5  # 6 meses
    r = 0.05  # 5%
    sigma = 0.2  # 20% volatilidad
    
    call_price = bs.price(S, K, T, r, sigma, "call")
    put_price = bs.price(S, K, T, r, sigma, "put")
    
    print(f"=== Black-Scholes Test ====")
    print(f"Spot: ${S}, Strike: ${K}, T: {T} años")
    print(f"Call Price: ${call_price:.2f}")
    print(f"Put Price: ${put_price:.2f}")
    
    greeks = bs.greeks(S, K, T, r, sigma, "call")
    print(f"\nGriegas Call:")
    for greek, value in greeks.items():
        print(f"  {greek}: {value:.4f}")
