import pandas as pd

def calculate_downtime(df):
    return df.groupby("equipment_id")["downtime_hours"].sum()

def calculate_fault_count(df):
    return df.groupby("equipment_id")["fault_occurred"].sum()

def calculate_mtbf(df):
    mtbf = {}
    for eq, data in df.groupby("equipment_id"):
        faults = data["fault_occurred"].sum()
        hours = data["running_hours"].sum()
        mtbf[eq] = round(hours / faults, 2) if faults > 0 else None
    return mtbf

def calculate_energy_per_hour(df):
    return df.groupby("equipment_id").apply(
        lambda x: x["energy_kwh"].sum() / x["running_hours"].sum()
    )
