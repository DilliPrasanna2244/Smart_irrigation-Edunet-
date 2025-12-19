import pandas as pd
from sklearn.preprocessing import MinMaxScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.multioutput import MultiOutputClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report
from sklearn.pipeline import Pipeline, make_pipeline
import joblib

# Load and clean
df = pd.read_csv("irrigation_machine.csv")
df.drop(columns=["Unnamed: 0"], inplace=True)

# Split features and targets
X = df.loc[:, df.columns.str.contains("sensor")]
y = df.loc[:, df.columns.str.contains("parcel")]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train model

rf = RandomForestClassifier(random_state=42)
rf = RandomForestClassifier(
    n_estimators=200,         # Number of trees
    max_depth=10,             # Maximum depth of each tree
    min_samples_split=4,      # Minimum samples to split a node
    min_samples_leaf=2,       # Minimum samples per leaf
    max_features='sqrt',      # Number of features to consider at each split ('auto', 'sqrt', 'log2', or int)
    random_state=42
)

# Scale the features adding pipeline for future engineering
final_pipeline = Pipeline(steps=[
    ('scaler', MinMaxScaler()),
    ('model', rf)
])
final_pipeline.fit(X_train, y_train)
# Evaluate
y_pred = final_pipeline.predict(X_test)
print(classification_report(y_test, y_pred, target_names=y.columns))

# # Use MultiOutputClassifier to handle multi-label classification
# from sklearn.ensemble import RandomForestClassifier
# from sklearn.multioutput import MultiOutputClassifier

# # Custom hyperparameters for RandomForest


# # Wrap it with MultiOutputClassifier
# model = MultiOutputClassifier(rf)

# # Train the model
# model.fit(X_train, y_train)

# y_pred = model.predict(X_test)
# print("Classification Report:")
# print(classification_report(y_test, y_pred, target_names=y.columns))

# print(df[['parcel_0', 'parcel_1', 'parcel_2']].sum())

# import joblib
# from sklearn.pipeline import Pipeline

# joblib.dump(model, "Farm_Irrigation_System.pkl")