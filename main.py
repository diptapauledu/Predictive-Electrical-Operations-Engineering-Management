# ==============================================
# Predictive Electrical Operations Engineering Management
# MAIN SCRIPT
# ==============================================

import pandas as pd

# ----------------------------------------------
# STEP-1: IMPORT OPERATIONAL METRICS
# ----------------------------------------------
from analytics.operations_metrics import (
    calculate_downtime,
    calculate_fault_count,
    calculate_mtbf,
    calculate_energy_per_hour
)

# ----------------------------------------------
# STEP-2: IMPORT PREDICTIVE MODEL
# ----------------------------------------------
from analytics.predictive_model import train_predictive_model

# ----------------------------------------------
# STEP-3: IMPORT DECISION SUPPORT
# ----------------------------------------------
from decision_support.maintenance_priority import generate_maintenance_priority

# ----------------------------------------------
# STEP-4: IMPORT VISUALS (EXACT — AS REQUESTED)
# ----------------------------------------------
from visuals.management_dashboard import (
    plot_risk_distribution,
    plot_downtime_by_equipment
)

# ----------------------------------------------
# LOAD DATA
# ----------------------------------------------
df = pd.read_csv("data/electrical_operations_data.csv")

print("\n==============================================")
print(" ELECTRICAL OPERATIONS PERFORMANCE METRICS ")
print("==============================================\n")

# ----------------------------------------------
# OPERATIONAL METRICS
# ----------------------------------------------
print("Downtime by Equipment (Hours):")
print(calculate_downtime(df), "\n")

print("Fault Count by Equipment:")
print(calculate_fault_count(df), "\n")

print("MTBF (Mean Time Between Failures):")
print(calculate_mtbf(df), "\n")

print("Average Energy per Running Hour (kWh/hr):")
print(calculate_energy_per_hour(df), "\n")

# ----------------------------------------------
# PREDICTIVE MAINTENANCE MODEL
# ----------------------------------------------
print("\n=== Predictive Maintenance Model Results ===\n")

model, report = train_predictive_model(df)

print("Classification Report:")
for label, metrics in report.items():
    if isinstance(metrics, dict):
        print(f"\n{label}:")
        for k, v in metrics.items():
            print(f"  {k}: {round(v, 2)}")

# ----------------------------------------------
# DECISION SUPPORT (ENGINEERING MANAGEMENT VIEW)
# ----------------------------------------------
print("\n==============================================")
print(" Maintenance Priority List (Engineering Management View)")
print("==============================================\n")

priority_list = generate_maintenance_priority(df)
print(priority_list)

# ----------------------------------------------
# VISUAL OUTPUTS (ENGINEERING MANAGEMENT)
# ----------------------------------------------
plot_risk_distribution(priority_list)
plot_downtime_by_equipment(df)
