import pandas as pd
import numpy as np

def run_simulation(monthly_mom, next_month_ret, long_n=5, short_n=5):
    """
    Iterates through time, picks top/bottom stocks, and calculates portfolio return.
    """
    portfolio_ret = []
    
    for date in monthly_mom.index[:-1]:
        current_signals = monthly_mom.loc[date].dropna()
        
        if len(current_signals) < (long_n + short_n):
            continue
            
        ranked = current_signals.sort_values(ascending=False)
        
        long_legs = ranked.head(long_n).index
        short_legs = ranked.tail(short_n).index
        
        avg_long_ret = next_month_ret.loc[date, long_legs].mean()
        avg_short_ret = next_month_ret.loc[date, short_legs].mean()
        
        net_return = (0.5 * avg_long_ret) + (0.5 * (-1 * avg_short_ret))
        
        portfolio_ret.append({
            'Date': date,
            'Long': ','.join(long_legs),
            'Short': ','.join(short_legs),
            'Return': net_return
        })
        
    return pd.DataFrame(portfolio_ret).set_index('Date')

def evaluate_performance(returns_series):
    """
    Calculates key risk/return metrics.
    Assumes monthly data.
    """
    stats = {}
    
    # 1. Total Return
    stats['Total Return'] = ((1 + returns_series).prod() - 1)
    
    # 2. Annualized Volatility (Monthly Std Dev * Sqrt(12))
    stats['Annual Volatility'] = returns_series.std() * np.sqrt(12)
    
    # 3. Sharpe Ratio (Return / Risk)
    if stats['Annual Volatility'] != 0:
        stats['Sharpe Ratio'] = stats['Total Return'] / stats['Annual Volatility']
    else:
        stats['Sharpe Ratio'] = 0
        
    # 4. Max Drawdown
    cum_returns = (1 + returns_series).cumprod()
    peak = cum_returns.cummax()
    drawdown = (cum_returns - peak) / peak
    stats['Max Drawdown'] = drawdown.min()
    
    return pd.Series(stats)