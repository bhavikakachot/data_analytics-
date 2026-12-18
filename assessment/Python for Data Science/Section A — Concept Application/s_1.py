"""
FOOD DELIVERY STARTUP — DATA SCIENCE LIFECYCLE PROJECT
Goal: Predict which restaurant zones will face HIGH order demand
between 7:00 PM and 9:00 PM.

HOW TO USE
1. Keep this script in the same folder as your order spreadsheet.
2. Expected input file: orders.xlsx
   You can change INPUT_FILE below to a CSV file if required.
3. Install the required libraries:
   pip install pandas numpy scikit-learn openpyxl matplotlib
4. Run:
   python food_delivery_peak_demand.py

EXPECTED INPUT COLUMNS
- order_datetime : date and time of the order
- restaurant_zone: zone where the restaurant/order belongs
- order_id       : unique order identifier (recommended)

Optional columns such as order_status, order_value, restaurant_id,
weather, or delivery_time can be used for further analysis.

This script reads the input spreadsheet and creates a NEW prediction
CSV file. It does not edit or overwrite the original spreadsheet.
"""

# ==============================================================
# STAGE 1 — PROBLEM DEFINITION
# ==============================================================

"""
Business problem:
Leadership currently makes staffing, restaurant-partner, and delivery
rider decisions using intuition. The company wants to identify the
restaurant zones likely to experience high demand from 7 PM to 9 PM.

Data science problem:
For each restaurant zone and date, predict whether the number of orders
between 7 PM and 9 PM will be HIGH or NOT HIGH.

Target variable:
orders_7_9pm = number of orders in a zone between 19:00 and 20:59.
high_demand  = 1 if demand is at or above the 75th percentile of the
               training-period demand; otherwise 0.

The 75th percentile is a practical starting definition of "high".
Leadership should confirm this business threshold before deployment.

Deliverable:
A signed-off problem statement containing:
- Business objective
- Prediction unit: one zone on one date
- Prediction window: 7 PM–9 PM
- Target definition and high-demand threshold
- Intended users and decisions (rider allocation, restaurant readiness)
- Success measures (especially recall for high-demand zones)

Important:
The model should be used to support operational decisions, not to
automatically penalize restaurants or riders.
"""


# ==============================================================
# STAGE 2 — DATA COLLECTION
# ==============================================================

"""
Collect the two years of historical order spreadsheets.

Useful fields:
- order_id
- order_datetime
- restaurant_zone
- restaurant_id
- order_status
- order_value
- delivery_time

Potential additional data:
- Weather and rainfall
- Public holidays and festivals
- Local events
- Promotions and discounts
- Restaurant opening hours
- Number of active riders

Data checks at collection time:
- Confirm the date range covers approximately two years.
- Confirm timestamps use one consistent time zone.
- Confirm each order belongs to the correct restaurant zone.
- Check whether cancelled/test orders should be excluded.
- Record the source and meaning of every column.

Deliverable:
A documented raw dataset, data dictionary, source list, and data
collection log. Keep an untouched copy of the original data.
"""

# ------------------------- CODE --------------------------------

from pathlib import Path
import pandas as pd
import numpy as np

INPUT_FILE = Path("orders.xlsx")  # Change to Path("orders.csv") if needed
OUTPUT_FILE = Path("peak_demand_predictions.csv")

if not INPUT_FILE.exists():
    raise FileNotFoundError(
        f"Cannot find {INPUT_FILE}. Put the spreadsheet beside this script "
        "or update INPUT_FILE with its correct path."
    )

if INPUT_FILE.suffix.lower() == ".csv":
    orders = pd.read_csv(INPUT_FILE)
elif INPUT_FILE.suffix.lower() in [".xlsx", ".xls"]:
    orders = pd.read_excel(INPUT_FILE)
else:
    raise ValueError("Input file must be CSV, XLSX, or XLS.")

required_columns = {"order_datetime", "restaurant_zone"}
missing_columns = required_columns - set(orders.columns)

if missing_columns:
    raise ValueError(f"Missing required columns: {sorted(missing_columns)}")

print("Raw data shape:", orders.shape)
print(orders.head())


# ==============================================================
# STAGE 3 — DATA PREPARATION
# ==============================================================

"""
Prepare reliable data before analysis or modelling.

Tasks:
1. Convert order_datetime into a real datetime value.
2. Remove rows with missing timestamps or zone names.
3. Remove duplicate orders using order_id, if that column exists.
4. Exclude cancelled orders if order_status is available and the
   business confirms that cancelled orders are not demand.
5. Keep orders placed from 7:00 PM up to, but not including, 9:00 PM.
6. Aggregate individual orders into daily zone-level order counts.
7. Add dates with zero orders so quiet zones/days are not ignored.
8. Create historical features using only earlier dates.

Do not fill missing zone names with a guessed zone. Investigate them.

Deliverable:
A clean, documented modelling table with one row per zone per date,
the 7–9 PM order count, and features that were available before the
prediction date.
"""

# ------------------------- CODE --------------------------------

orders["order_datetime"] = pd.to_datetime(
    orders["order_datetime"], errors="coerce"
)

orders["restaurant_zone"] = (
    orders["restaurant_zone"].astype("string").str.strip()
)

orders = orders.dropna(
    subset=["order_datetime", "restaurant_zone"]
).copy()

orders = orders[orders["restaurant_zone"] != ""].copy()

if "order_id" in orders.columns:
    orders = orders.drop_duplicates(subset=["order_id"])

if "order_status" in orders.columns:
    # Adjust these values to match the actual spreadsheet's status labels.
    cancelled_labels = {"cancelled", "canceled"}
    status = orders["order_status"].astype("string").str.lower().str.strip()
    orders = orders[~status.isin(cancelled_labels)].copy()

# Select the 7 PM to 9 PM period: 19:00:00 <= time < 21:00:00
orders["hour"] = orders["order_datetime"].dt.hour
evening_orders = orders[
    (orders["hour"] >= 19) & (orders["hour"] < 21)
].copy()

if evening_orders.empty:
    raise ValueError("No orders were found between 7 PM and 9 PM.")

evening_orders["date"] = evening_orders["order_datetime"].dt.normalize()

# Count orders. If order_id is absent, count spreadsheet rows.
if "order_id" in evening_orders.columns:
    daily_counts = (
        evening_orders.groupby(["date", "restaurant_zone"])["order_id"]
        .nunique()
        .rename("orders_7_9pm")
        .reset_index()
    )
else:
    daily_counts = (
        evening_orders.groupby(["date", "restaurant_zone"])
        .size()
        .rename("orders_7_9pm")
        .reset_index()
    )

# Build a complete date-zone panel, including zero-order days.
all_dates = pd.date_range(
    daily_counts["date"].min(),
    daily_counts["date"].max(),
    freq="D"
)
all_zones = sorted(daily_counts["restaurant_zone"].dropna().unique())

full_index = pd.MultiIndex.from_product(
    [all_dates, all_zones],
    names=["date", "restaurant_zone"]
)

panel = (
    daily_counts.set_index(["date", "restaurant_zone"])
    .reindex(full_index, fill_value=0)
    .reset_index()
)

panel["orders_7_9pm"] = panel["orders_7_9pm"].astype(int)
panel = panel.sort_values(["restaurant_zone", "date"]).reset_index(drop=True)

# Calendar features known in advance.
panel["day_of_week"] = panel["date"].dt.dayofweek
panel["month"] = panel["date"].dt.month
panel["is_weekend"] = (panel["day_of_week"] >= 5).astype(int)

# Historical demand features. shift(1) prevents using today's actual
# demand to predict today's demand (which would be data leakage).
zone_groups = panel.groupby("restaurant_zone")["orders_7_9pm"]

panel["lag_1_day"] = zone_groups.shift(1)
panel["lag_7_days"] = zone_groups.shift(7)

panel["rolling_mean_7_days"] = (
    panel.groupby("restaurant_zone")["orders_7_9pm"]
    .transform(lambda values: values.shift(1).rolling(7).mean())
)

panel = panel.dropna(
    subset=["lag_1_day", "lag_7_days", "rolling_mean_7_days"]
).copy()

if panel.empty:
    raise ValueError(
        "Not enough history to create 7-day lag features. "
        "Check that the spreadsheet contains a sufficiently long date range."
    )

print("Prepared modelling data shape:", panel.shape)
print(panel.head())


# ==============================================================
# STAGE 4 — EXPLORATION / EXPLORATORY DATA ANALYSIS (EDA)
# ==============================================================

"""
Explore the data to understand demand patterns before modelling.

Questions:
- Which zones receive the most 7–9 PM orders?
- Which weekdays have the highest evening demand?
- Does demand increase on weekends?
- Are there seasonal or monthly patterns?
- Are there unusual spikes or sudden drops?
- Are some zones missing data for long periods?

Useful analysis:
- Summary statistics (mean, median, maximum, percentiles)
- Zone-wise order counts
- Day-of-week comparisons
- Daily demand trend charts
- Outlier and missing-data checks

Do not assume that a high order count always means a problem. Compare
demand with restaurant capacity and available delivery riders.

Deliverable:
An EDA report/dashboard containing charts, summary tables, data-quality
findings, demand patterns, and business insights.
"""

# ------------------------- CODE --------------------------------

print("\nOverall evening demand summary:")
print(panel["orders_7_9pm"].describe())

print("\nAverage 7–9 PM demand by zone:")
zone_summary = (
    panel.groupby("restaurant_zone")["orders_7_9pm"]
    .agg(["mean", "median", "max", "sum"])
    .sort_values("mean", ascending=False)
)
print(zone_summary)

print("\nAverage demand by day of week (0=Monday, 6=Sunday):")
print(
    panel.groupby("day_of_week")["orders_7_9pm"]
    .mean()
    .round(2)
)

# Optional visual exploration.
import matplotlib.pyplot as plt

zone_summary["mean"].sort_values(ascending=False).plot(
    kind="bar",
    title="Average 7–9 PM Orders by Restaurant Zone",
    xlabel="Restaurant Zone",
    ylabel="Average orders"
)
plt.tight_layout()
plt.show()

daily_total = panel.groupby("date")["orders_7_9pm"].sum()
daily_total.plot(
    figsize=(10, 4),
    title="Daily 7–9 PM Orders Across All Zones",
    xlabel="Date",
    ylabel="Orders"
)
plt.tight_layout()
plt.show()


# ==============================================================
# STAGE 5 — MODELLING
# ==============================================================

"""
Train a model to classify whether a zone-date will have high demand.

Model approach:
- Use a time-based split: earlier dates for training, later dates for
  testing. Do not randomly split time-series data.
- Define "high demand" using the 75th percentile of TRAINING demand.
- Use calendar features and previous demand features.
- Use a Random Forest classifier as a practical baseline.
- Encode restaurant_zone as a categorical feature.
- Do not include the actual orders_7_9pm value as an input feature.

Possible later improvements:
- Compare Random Forest with Gradient Boosting or other models.
- Add weather, promotions, holidays, and local-event features.
- Forecast order counts with a regression/time-series model.
- Tune model parameters using time-aware validation.

Deliverable:
A trained and versioned model, feature list, target definition,
training configuration, and reproducible training code.
"""

# ------------------------- CODE --------------------------------

from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    classification_report,
    confusion_matrix,
    accuracy_score,
    precision_score,
    recall_score,
    f1_score
)

panel = panel.sort_values("date").reset_index(drop=True)

unique_dates = np.array(sorted(panel["date"].unique()))
if len(unique_dates) < 10:
    raise ValueError(
        "Too few dates remain for a reliable time-based train/test split."
    )

split_position = int(len(unique_dates) * 0.80)
split_position = min(max(split_position, 1), len(unique_dates) - 1)
split_date = unique_dates[split_position]

train = panel[panel["date"] < split_date].copy()
test = panel[panel["date"] >= split_date].copy()

if train.empty or test.empty:
    raise ValueError("Training or testing data is empty.")

# Threshold is calculated ONLY from training data.
high_demand_threshold = train["orders_7_9pm"].quantile(0.75)

train["high_demand"] = (
    train["orders_7_9pm"] >= high_demand_threshold
).astype(int)

test["high_demand"] = (
    test["orders_7_9pm"] >= high_demand_threshold
).astype(int)

feature_columns = [
    "restaurant_zone",
    "day_of_week",
    "month",
    "is_weekend",
    "lag_1_day",
    "lag_7_days",
    "rolling_mean_7_days"
]

X_train = train[feature_columns]
X_test = test[feature_columns]
y_train = train["high_demand"]
y_test = test["high_demand"]

if y_train.nunique() < 2:
    raise ValueError(
        "Training target contains only one class. Review the high-demand "
        "definition or use more historical data."
    )

preprocessor = ColumnTransformer(
    transformers=[
        (
            "zone_encoder",
            OneHotEncoder(handle_unknown="ignore"),
            ["restaurant_zone"]
        )
    ],
    remainder="passthrough"
)

model = Pipeline(
    steps=[
        ("preprocessor", preprocessor),
        (
            "classifier",
            RandomForestClassifier(
                n_estimators=300,
                random_state=42,
                class_weight="balanced",
                min_samples_leaf=2
            )
        )
    ]
)

model.fit(X_train, y_train)

test["predicted_high_demand"] = model.predict(X_test)
test["high_demand_probability"] = model.predict_proba(X_test)[:, 1]

print("\nTraining rows:", len(train))
print("Testing rows:", len(test))
print("Training starts before:", split_date)
print("High-demand threshold (training data):", high_demand_threshold)


# ==============================================================
# STAGE 6 — EVALUATION
# ==============================================================

"""
Evaluate the model on the later, unseen test period.

Important measures:
- Precision: Of zones predicted as high demand, how many really were?
- Recall: Of all truly high-demand zones, how many did the model find?
- F1-score: Balance between precision and recall.
- Confusion matrix: Counts correct and incorrect classifications.
- Accuracy: Overall percentage correct; do not use it alone if high
  demand is much less common than normal demand.

For this business problem, recall is especially important: missing a
genuinely high-demand zone may leave the company short of riders or
restaurant capacity. But very low precision can cause unnecessary
staffing costs. Leadership must choose the trade-off.

Also compare the model with a simple baseline, such as predicting
every zone as NOT HIGH, and measure performance by zone and by weekday.

Before deployment:
- Check performance across different zones and months.
- Check for data leakage and changes in business operations.
- Confirm the model is better than a simple baseline.
- Run a pilot and monitor real outcomes.
- Retrain when demand patterns change.

Deliverable:
A model evaluation report with test-period metrics, confusion matrix,
zone-level results, baseline comparison, limitations, and a go/no-go
deployment recommendation.
"""

# ------------------------- CODE --------------------------------

print("\n===== MODEL EVALUATION =====")
print("Accuracy:", round(accuracy_score(y_test, test["predicted_high_demand"]), 3))
print("Precision:", round(
    precision_score(y_test, test["predicted_high_demand"], zero_division=0), 3
))
print("Recall:", round(
    recall_score(y_test, test["predicted_high_demand"], zero_division=0), 3
))
print("F1-score:", round(
    f1_score(y_test, test["predicted_high_demand"], zero_division=0), 3
))

print("\nConfusion matrix:")
print(confusion_matrix(y_test, test["predicted_high_demand"]))

print("\nClassification report:")
print(classification_report(
    y_test,
    test["predicted_high_demand"],
    zero_division=0
))

# Simple baseline: predict NOT HIGH for every test row.
baseline_predictions = np.zeros(len(y_test), dtype=int)
print("\nBaseline accuracy (always predict NOT HIGH):",
      round(accuracy_score(y_test, baseline_predictions), 3))

# Display and save the predicted high-demand zones from the test period.
predictions = test[
    [
        "date",
        "restaurant_zone",
        "orders_7_9pm",
        "predicted_high_demand",
        "high_demand_probability"
    ]
].copy()

predictions = predictions.sort_values(
    ["date", "high_demand_probability"],
    ascending=[True, False]
)

predictions.to_csv(OUTPUT_FILE, index=False)

print(f"\nPredictions saved to NEW file: {OUTPUT_FILE.resolve()}")
print("\nHighest predicted demand rows:")
print(
    predictions[predictions["predicted_high_demand"] == 1]
    .head(10)
    .to_string(index=False)
)


# ==============================================================
# WHERE GENERATIVE AI FITS INTO THE LIFECYCLE
# ==============================================================

"""
GENERATIVE AI USE CASE 1 — DATA PREPARATION

How AI can help:
- Explain unfamiliar spreadsheet columns and suggest a data dictionary.
- Draft pandas code to parse inconsistent dates and standardize zone names.
- Suggest checks for duplicates, missing values, invalid timestamps,
  and inconsistent order-status labels.
- Help write documentation for the cleaning steps.

Human review risk:
AI may incorrectly assume that two different zone names refer to the
same location, or may recommend deleting valid records. If accepted
without checking the original data and business rules, this can distort
the demand counts and train the model on incorrect data.

Human control:
A data analyst must verify mappings, cleaning rules, row counts, and
sample records against the source spreadsheet.


GENERATIVE AI USE CASE 2 — EXPLORATION / EDA

How AI can help:
- Draft Python code for zone-wise, weekday, and monthly analysis.
- Suggest useful charts and questions to investigate.
- Summarize verified statistical outputs in plain language.
- Help turn confirmed findings into a first draft of an EDA report.

Human review risk:
AI may invent a business explanation or confuse correlation with
causation. For example, it might claim that a festival caused a demand
spike even when no festival or event data was checked.

Human control:
The analyst must verify every number against the dataset, inspect
the charts, check supporting evidence, and distinguish facts from
possible explanations.


FINAL PROJECT DELIVERABLES
1. Problem definition and agreed high-demand target.
2. Raw data inventory and data dictionary.
3. Clean zone-date modelling dataset.
4. EDA report with charts and business findings.
5. Trained model and reproducible code.
6. Evaluation report and deployment recommendation.
7. Prediction output: peak_demand_predictions.csv.

BUSINESS OUTCOME
The operations team can use the predicted high-demand zones to plan
delivery-rider availability, prepare restaurant partners, and reduce
avoidable delays during the 7–9 PM peak period.

LIMITATIONS
This is a baseline example. Its quality depends on the actual spreadsheet,
correct timestamps, enough history, and the usefulness of the features.
The 75th-percentile threshold is a starting business rule, not a universal
definition of peak demand. Before production use, add relevant external
features, validate with operations teams, monitor model drift, and
retrain regularly.
"""
