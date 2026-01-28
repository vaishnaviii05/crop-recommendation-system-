# 🌾 Crop Recommendation System using Machine Learning

Crop Recommendation System is an AI-powered web application that uses machine learning to suggest the most suitable crop based on soil nutrients and climatic conditions. It also provides ideal growing requirements for selected crops, helping in data-driven and efficient agricultural decision-making.

## 🚀 Features

Predicts best crop using ML (Random Forest)

Takes soil and climate inputs (N, P, K, temperature, humidity, pH, rainfall)

Shows crop image along with prediction

Also suggests ideal conditions for a selected crop

Beautiful glassmorphism UI using HTML & CSS

Flask-based web application

## 🧠 Technology Stack

Python

Flask

Scikit-learn

Pandas, NumPy

HTML, CSS

## 📁 Project Structure
crop-recommendation-system/
 ├── static/
 │    ├── style.css
 │    └── crops/
 ├── templates/
 │    └── index.html
 ├── app.py
 ├── train_model.py
 ├── crop_model.pkl
 ├── Crop_recommendation.csv
 ├── requirements.txt
 └── README.md

## 📊 Dataset

Dataset: Crop_recommendation.csv

Contains soil nutrients and climate data

Columns: N, P, K, temperature, humidity, ph, rainfall, label

## 🧪 Model Training

To train the model again:

python train_model.py


This will generate:

crop_model.pkl

▶️ How to Run the Project
1️⃣ Install Dependencies
pip install -r requirements.txt

2️⃣ Run the Flask App
python app.py

3️⃣ Open in Browser
http://127.0.0.1:5000/

## 🖼️ Output

Predicts the best crop based on soil & weather inputs

Displays crop image and name

Also shows ideal growing conditions for selected crops

## 📈 Machine Learning Algorithm Used

Random Forest Classifier

Achieves ~99% accuracy on the dataset

## 🏆 Use Cases

Smart farming assistance

Decision support for farmers

Educational and academic projects

Agriculture-based AI systems

## Demo
![crop output](https://github.com/user-attachments/assets/1d0296f5-e015-416d-bec0-e93fc85d7cc7)


## 👩‍💻 Author

Vaishnavi Singh
MCA | Machine Learning & Web Development

## 📜 License

This project is for educational and academic purposes only.
