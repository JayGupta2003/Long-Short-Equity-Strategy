import pandas as pd

def calculate_momentum(prices, lookback=252):
    """
    Calculates returns over the lookback period.
    Default is 12-month momentum (252 trading days).
    """
    return prices.pct_change(lookback)

def prepare_monthly_data(momentum, prices):
    """
    Aligns momentum signals with NEXT month's returns.
    """
    monthly_mom = momentum.resample('BME').last()
    monthly_prices = prices.resample('BME').last()
    
    next_month_ret = monthly_prices.pct_change().shift(-1)
    
    return monthly_mom, next_month_ret