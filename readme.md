⚡ Electricity Bill Prediction using Decision Tree Regression

Predict your monthly electricity bill (PKR) using machine learning!
This project uses a Decision Tree Regressor to estimate electricity costs based on household appliance usage and automatically updates the dataset with new predictions.

🚀 Features

📊 Trains a Decision Tree Regression model

🧠 Predicts monthly electricity bills in PKR

📈 Evaluates model accuracy using R² Score

📝 Automatically appends new user data to the dataset

💾 Saves updated data back to CSV for future training

🧮 Input Parameters

The model predicts electricity bills using the following features:

Feature	Description
Fans	Number of fans
ACs	Number of air conditioners
Lights	Number of lights
Usage Hours	Daily usage hours
Members	Number of household members

📂 Project Structure

📦 electricity-bill-predictor
 ┣ 📄 linear_regression_dataset.csv
 ┣ 📄 electricity_bill_predictor.py
 ┗ 📄 README.md


🛠️ Technologies Used

🐍 Python

📦 Pandas

🤖 Scikit-learn

🌳 Decision Tree Regressor

▶️ How to Run

Clone the repository:

git clone https://github.com/your-username/electricity-bill-predictor.git


Navigate to the project folder:

cd electricity-bill-predictor


Run the script:

python electricity_bill_predictor.py

💡 Example Output
Accuracy (R² Score) = 92.45%

Enter your number of fans: 3
Enter your number of ACs: 1
Enter the number of lights: 6
Enter the usage hours: 8
Enter the number of members: 4

Predicted Monthly Bill: 12450 PKR

New data added to dataset.

📈 Model Evaluation

Metric Used: R² Score

Purpose: Measures how well the model explains the variance in electricity bills

Higher R² = Better prediction accuracy ✔️

🔄 Auto Dataset Expansion

Every time you make a prediction:

The new data is automatically added to linear_regression_dataset.csv

This allows continuous improvement and retraining in the future