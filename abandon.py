import streamlit as st
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score

st.title(" 🥞 Cart Abandonment Predictor")

# cart_value, num_items, discount (1=yes, 0=no), previous_orders
X = [
    [5000, 2, 1, 5],
    [8000, 3, 1, 3],
    [60000, 8, 0, 0],
    [45000, 6, 0, 1],
    [12000, 4, 1, 2],
    [70000, 9, 0, 0],
    [3000, 1, 1, 8],
    [55000, 7, 0, 0],
    [15000, 3, 0, 4],
    [9000, 2, 1, 6],
    [65000, 8, 0, 1],
    [20000, 5, 1, 3],
    [40000, 6, 0, 0],
    [7000, 2, 0, 7],
    [10000, 3, 1, 4],
    [75000, 9, 0, 0],
    [18000, 4, 1, 2],
    [50000, 7, 0, 1],
    [4000, 1, 1, 9],
    [35000, 5, 0, 0],
]

# 1 = abandoned, 0 = completed purchase
y = [0, 0, 1, 1, 0, 1, 0, 1, 0, 0,
     1, 0, 1, 0, 0, 1, 0, 1, 0, 1]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42
)

model = RandomForestClassifier(random_state=42)
model.fit(X_train, y_train)

y_pred = model.predict(X_test)

st.subheader("📊 Model Metrics")
st.write("Accuracy:", accuracy_score(y_test, y_pred))
st.write("Precision:", precision_score(y_test, y_pred))
st.write("Recall:", recall_score(y_test, y_pred))
st.write("F1 Score:", f1_score(y_test, y_pred))

st.divider()

st.subheader("🧑 Predict for a New Customer")

currency = st.selectbox("Currency", ["₦ Naira", "$ Dollar"])
cart_value = st.number_input("Cart value", 10, 100000, 25000)
num_items = st.slider("Number of items", 1, 20, 3)
discount = st.selectbox("Discount offered?", ["No", "Yes"])
previous_orders = st.slider("Previous orders", 0, 20, 2)

if st.button("Predict"):
    if currency == "$ Dollar":
        cart_value = cart_value * 1500

    discount = 1 if discount == "Yes" else 0

    customer = [[cart_value, num_items, discount, previous_orders]]
    prediction = model.predict(customer)[0]

    if prediction == 1:
        st.error("⚠️ WILL ABANDON")
    else:
        st.success("✅ WILL COMPLETE PURCHASE")