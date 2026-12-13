"""Transparent, level-month planning arithmetic using only the user's inputs."""
import math
import pandas as pd

def investment_scenario(volume,price,product_cost,variable_cost,fixed_cost,initial_cash):
 values=[volume,price,product_cost,variable_cost,fixed_cost,initial_cash]
 if any(v is None or isinstance(v,bool) or not isinstance(v,(int,float)) or not math.isfinite(v) or v<0 for v in values):return None
 unit=price-product_cost-variable_cost
 revenue=volume*price;expenses=volume*(product_cost+variable_cost)+fixed_cost;contribution=revenue-expenses
 return {'revenue':revenue,'expenses':expenses,'unit_contribution':unit,'monthly_contribution':contribution,
         'break_even_lb':fixed_cost/unit if unit>0 else None,
         'recovery_months':initial_cash/contribution if contribution>0 else (0 if initial_cash==0 else None),
         'cash_curve':pd.DataFrame([{'Month':month,'Unrecovered / recovered cash ($)':-initial_cash+month*contribution} for month in range(25)])}
