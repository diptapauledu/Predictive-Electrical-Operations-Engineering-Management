from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report


def train_predictive_model(df):
    features = [
        "running_hours",
        "energy_kwh",
        "downtime_hours",
        "last_maintenance_days"
    ]

    X = df[features]
    y = df["failure_next_30_days"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.3, random_state=42
    )

    model = LogisticRegression()
    model.fit(X_train, y_train)

    y_pred = model.predict(X_test)

    report = classification_report(
        y_test,
        y_pred,
        output_dict=True,
        zero_division=0
    )

    return model, report
