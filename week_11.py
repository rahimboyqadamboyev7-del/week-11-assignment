def start_charging\
    (drivers_db, stations_db, driver_id, station_id, kwh_amount):

    if driver_id not in drivers_db:
        raise KeyError("Driver not found")
    
    if station_id not in stations_db:
        raise KeyError("Station offline")
    
    if not isinstance(kwh_amount, (int, float)): #Professor, we have already covered "isinstance" method if you remember. I reminded you.
        raise ValueError("Invalid kWh amount: Input must be a number.")
    
    if kwh_amount <= 0:
        raise ValueError("Invalid kWh amount: Value must be greater than zero.")
 
    price_per_kwh = stations_db[station_id]["price_per_kwh"]
    total_cost = kwh_amount * price_per_kwh

    if drivers_db[driver_id]["plan"] == "Subscriber":
        total_cost = total_cost * 0.75

    if drivers_db[driver_id]["wallet"] < total_cost:
        raise ValueError("Insufficient funds")
    
    drivers_db[driver_id]["wallet"] -= total_cost
    return float(total_cost)

def batch_charge_requests(drivers_db, stations_db, request_list):
    revenue = 0.0
    denied_sessions = 0
    for request in request_list:
        d_id, s_id, amt = request 
        
        try:
            cost = start_charging(drivers_db, stations_db, d_id, s_id, amt)
            revenue += cost

        except (KeyError, ValueError) as e:
            print(f"Charge Error for {d_id}: {e}")
            denied_sessions += 1

    return {'revenue': revenue, 'denied_sessions': denied_sessions}

stations = {
    "S_Fast": {"price_per_kwh": 0.50},
    "S_Slow": {"price_per_kwh": 0.20}
}

drivers = {
    "D1": {"wallet": 10.0, "plan": "Guest"},
    "D2": {"wallet": 10.0, "plan": "Subscriber"} 
}

requests = [
    ("D1", "S_Slow", 20),      
    ("D2", "S_Fast", 20),      
    ("D1", "S_Fast", 50),      
    ("D1", "S_Hyper", 10),     
    ("D9", "S_Slow", 10),    
    ("D1", "S_Slow", -5)      
]

result = batch_charge_requests(drivers, stations, requests)
print( result)
















