import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

# =========================
# 1. LOAD DATA
# =========================
df = pd.read_csv("student-mat.csv", sep=";")

# Make sure the grades are numbers (in some files they are quoted text)
for col in ["G1", "G2", "G3"]:
    df[col] = pd.to_numeric(df[col])

# yes/no -> 1/0
df["higher"] = (df["higher"] == "yes").astype(int)
df["internet"] = (df["internet"] == "yes").astype(int)

FEATURES = [
    "absences", "studytime", "failures", "G1", "G2",
    "traveltime", "freetime", "goout", "higher", "internet", "Dalc"
]

df = df[FEATURES + ["G3"]]
df = df[df["G3"] > 0]
print(df.head())
print(df.shape)
print("Missing Value :")
print(df.isnull().sum())

# =========================
# 2. X AND Y
# =========================
X = df[FEATURES]
Y = df["G3"]
print("X shape :", X.shape)
print("Y shape :", Y.shape)

# =========================
# 3. TRAIN / TEST SPLIT
# =========================
X_train, X_test, y_train, y_test = train_test_split(
    X, Y, test_size=0.2, random_state=42
)

print("X_train:", X_train.shape)
print("X_test:", X_test.shape)
print("Y_train:", y_train.shape)
print("Y_test:", y_test.shape)

# =========================
# 4. TRAIN THE MODEL
# =========================
model = LinearRegression()
model.fit(X_train, y_train)
print("Model trained successfully!")

# Effect of each factor on the final grade
coef = pd.Series(model.coef_, index=FEATURES).sort_values()
print("\nCoefficients (effect of +1 on the predicted grade):")
print(coef)

# =========================
# 5. EVALUATE THE MODEL
# =========================
y_pred = model.predict(X_test)

print("\nPredicted Grades:")
print(y_pred)

mae = mean_absolute_error(y_test, y_pred)
mse = mean_squared_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

print("MAE:", mae)
print("MSE:", mse)
print("R2 Score:", r2)

# =========================
# 6. TEST WITH NEW STUDENTS
# =========================
new_student_1 = pd.DataFrame([{
    "absences": 5, "studytime": 3, "failures": 0, "G1": 12, "G2": 14,
    "traveltime": 1, "freetime": 3, "goout": 2,
    "higher": 1, "internet": 1, "Dalc": 1
}])
print("Predicted Final Grade (student 1):", model.predict(new_student_1[FEATURES])[0])

new_student_2 = pd.DataFrame([{
    "absences": 5, "studytime": 2, "failures": 0, "G1": 10, "G2": 9,
    "traveltime": 3, "freetime": 4, "goout": 4,
    "higher": 1, "internet": 0, "Dalc": 2
}])
print("Predicted Final Grade (student 2):", model.predict(new_student_2[FEATURES])[0])

# =========================
# 7. SAVE THE MODEL
# =========================
joblib.dump(model, "student_model.pkl")
print("Model saved successfully!")




import pandas as pd

# قراءة البيانات
df = pd.read_csv("student-mat.csv", sep=";")

# حساب العلاقة بين المتغيرات والمعدل
print(df[["Dalc", "Walc", "G3"]].corr(method="spearman"))

# حساب متوسط المعدل حسب Dalc
print(df.groupby("Dalc")["G3"].mean())

# حساب متوسط المعدل حسب Walc
print(df.groupby("Walc")["G3"].mean())