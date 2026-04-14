import numpy as np

def calculate_inventory_advanced(forecast, lead_time, service_level=1.65,
                                 ordering_cost=50, holding_cost=2):

    demand_mean = np.mean(forecast)
    demand_std = np.std(forecast)

    # Safety Stock
    safety_stock = service_level * demand_std * np.sqrt(lead_time)

    # Reorder Point
    reorder_point = demand_mean * lead_time + safety_stock

    # Annual Demand (approx)
    annual_demand = demand_mean * 365

    # EOQ
    eoq = np.sqrt((2 * annual_demand * ordering_cost) / holding_cost)

    # Final Order Quantity
    order_quantity = max(eoq, reorder_point)

    return safety_stock, reorder_point, eoq, order_quantity

# Old function (for compatibility)
def calculate_inventory(forecast, lead_time):
    demand_mean = np.mean(forecast)
    demand_std = np.std(forecast)

    safety_stock = 1.65 * demand_std * np.sqrt(lead_time)
    reorder_point = demand_mean * lead_time + safety_stock

    return safety_stock, reorder_point