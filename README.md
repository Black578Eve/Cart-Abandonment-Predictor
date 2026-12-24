# 🥞 Cart Abandonment Predictor

A machine learning web app that predicts whether a customer will abandon their cart or complete their purchase.

Built with Python, Streamlit, and Scikit-learn.

## Features

- Predicts cart abandonment using a Random Forest Classifier
- Supports both Naira (₦) and Dollar ($) cart values
- Dollar values are converted to Naira at ₦1,500 = $1
- Shows model Accuracy, Precision, Recall, and F1 Score

## Inputs

- **Currency:** ₦ Naira or $ Dollar
- **Cart value:** Total value of items in the cart
- **Number of items:** 1 to 10
- **Discount offered:** Yes or No
- **Previous orders:** 0 to 10

## Output

- ⚠️ **WILL ABANDON**
- ✅ **WILL COMPLETE PURCHASE**

## Model

- **Algorithm:** Random Forest Classifier
- **Target:** `1 = abandoned`, `0 = completed purchase`
- **Train/Test Split:** 75% train, 25% test
- **Features:** `cart_value`, `num_items`, `discount`, `previous_orders`

