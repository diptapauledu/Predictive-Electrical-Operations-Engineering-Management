import matplotlib.pyplot as plt

def plot_risk_distribution(priority_df):
    """
    Bar chart showing number of equipments by risk level
    """
    risk_counts = priority_df["risk_level"].value_counts()

    plt.figure()
    risk_counts.plot(kind="bar")
    plt.title("Equipment Risk Distribution (Management View)")
    plt.xlabel("Risk Level")
    plt.ylabel("Number of Equipments")
    plt.tight_layout()
    plt.show()


def plot_downtime_by_equipment(df):
    """
    Bar chart showing downtime hours per equipment
    """
    downtime = df.groupby("equipment_id")["downtime_hours"].sum()

    plt.figure()
    downtime.plot(kind="bar")
    plt.title("Downtime by Equipment (Hours)")
    plt.xlabel("Equipment ID")
    plt.ylabel("Downtime Hours")
    plt.tight_layout()
    plt.show()
