🚢 Titanic Survival Prediction

📌 Project Overview
This project predicts whether a passenger survived the Titanic disaster using Machine Learning.
It uses passenger details like age, gender, class, and family information to make predictions.

🎯 Objective
Build a classification model to predict survival
Perform feature engineering (Title, Family Size, IsAlone)
Handle missing data
Train and evaluate ML model

📊 Dataset
Source: Kaggle Titanic Dataset
Features include:
Age
Sex
Pclass
Fare
Embarked
SibSp, Parch

⚙️ Technologies Used
Python
Pandas
Scikit-learn
Joblib / Pickle

🔧 Feature Engineering
Extracted Title from Name
Created FamilySize
Created IsAlone feature
Handled missing values

🤖 Model Used
Random Forest Classifier

📈 Model Performance
Accuracy: ~80-85% (approx)

💾 Model Saving
Model is saved using joblib/pickle:
joblib.dump(model, "titanic_model.pkl")

🚀 How to Run
Clone the repository
Install dependencies:
pip install -r requirements.txt
Run the notebook or app

🔮 Example Prediction
Input:
Age: 25
Sex: Male
Class: 3
Output:❌ Not Survived
