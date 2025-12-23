def generate_maintenance_priority(df):
    risk_scores = []

    for _, row in df.iterrows():
        score = 0

        if row["downtime_hours"] > 2:
            score += 2
        if row["last_maintenance_days"] > 30:
            score += 2
        if row["energy_kwh"] / row["running_hours"] > 20:
            score += 1
        if row["fault_occurred"] == 1:
            score += 2

        if score >= 5:
            risk = "High"
        elif score >= 3:
            risk = "Medium"
        else:
            risk = "Low"

        risk_scores.append(risk)

    df["risk_level"] = risk_scores

    priority_df = df.sort_values(
        by=["risk_level", "downtime_hours"],
        ascending=[True, False]
    )

    return priority_df[
        ["equipment_id", "equipment_type", "risk_level",
         "downtime_hours", "last_maintenance_days"]
    ]
