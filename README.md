# Student Performance Prediction System
## Final Year Project

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Flask](https://img.shields.io/badge/Flask-2.0+-green.svg)
![Machine Learning](https://img.shields.io/badge/ML-Scikit--learn-orange.svg)

## 📋 Project Overview

The **Student Performance Prediction System** is a machine learning-based web application that predicts whether a student will pass or fail based on their study hours, attendance percentage, and previous scores. This system uses Logistic Regression to make predictions and is deployed using Flask web framework.

## 🎯 Objectives

- Predict student performance based on key academic indicators
- Provide an intuitive web interface for easy predictions
- Help educators identify at-risk students early
- Demonstrate practical application of machine learning in education

## 🛠️ Technologies Used

- **Programming Language**: Python 3.8+
- **Web Framework**: Flask
- **Machine Learning**: Scikit-learn
- **Data Analysis**: Pandas, NumPy
- **Data Visualization**: Matplotlib, Seaborn
- **Frontend**: HTML5, CSS3
- **Model Serialization**: Pickle

## 📊 Features

1. **Machine Learning Model**: Logistic Regression classifier trained on student data
2. **Web Interface**: User-friendly HTML form for input
3. **Real-time Predictions**: Instant results based on input parameters
4. **Model Persistence**: Trained model saved using pickle for deployment
5. **Responsive Design**: Clean and professional UI

## 🗂️ Project Structure

```
Student_Performance_Project/
│
├── app.py                          # Flask application
├── model.pkl                       # Trained ML model
├── student_data.csv                # Dataset
├── student_performance.ipynb       # Jupyter notebook with ML pipeline
├── requirements.txt                # Project dependencies
├── README.md                       # Project documentation
├── PROJECT_REPORT.md               # Detailed project report
│
└── templates/
    └── index.html                  # Web interface
```

## 🚀 Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Step 1: Clone or Download the Project
```bash
cd Student_Performance_Project
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Run the Application
```bash
python app.py
```

### Step 4: Access the Application
Open your web browser and navigate to:
```
http://127.0.0.1:5000/
```

## 📝 How to Use

1. **Enter Student Details**:
   - Study Hours: Number of hours spent studying (0-10+)
   - Attendance: Attendance percentage (0-100%)
   - Previous Score: Previous exam score (0-100)

2. **Click Predict**: The system will analyze the data and predict the outcome

3. **View Results**: The prediction (PASS ✅ or FAIL ❌) will be displayed

## 🧮 Model Information

- **Algorithm**: Logistic Regression
- **Features**: Study Hours, Attendance, Previous Score
- **Target Variable**: Result (0 = Fail, 1 = Pass)
- **Training Data**: 10 student records
- **Test Split**: 80-20 train-test split

### Model Performance
- Training accuracy demonstrated in notebook
- Confusion matrix analysis available
- Model saved as `model.pkl` for deployment

## 📈 Dataset

The dataset includes the following features:

| Feature | Description | Range |
|---------|-------------|-------|
| StudyHours | Daily study hours | 1-10 |
| Attendance | Attendance percentage | 30-90% |
| PreviousScore | Previous exam score | 25-85 |
| Result | Pass/Fail indicator | 0 (Fail) / 1 (Pass) |

## 🔬 Methodology

1. **Data Collection**: Created synthetic student performance data
2. **Data Analysis**: Exploratory data analysis using pandas
3. **Data Visualization**: Visual analysis using matplotlib and seaborn
4. **Model Training**: Trained Logistic Regression model
5. **Model Evaluation**: Assessed performance using accuracy and confusion matrix
6. **Model Deployment**: Saved model and created Flask web application
7. **Web Interface**: Developed user-friendly HTML form

## 🎓 Academic Applications

This system can be used by:
- **Teachers**: Identify students who need extra attention
- **Educational Institutions**: Monitor overall class performance
- **Students**: Understand factors affecting their performance
- **Counselors**: Provide targeted academic support

## 🔮 Future Enhancements

- [ ] Add more features (homework completion, extracurricular activities)
- [ ] Implement multiple ML algorithms and comparison
- [ ] Add data visualization on the web interface
- [ ] Include student performance history tracking
- [ ] Add authentication system for teachers/admin
- [ ] Export prediction reports as PDF
- [ ] Implement batch prediction for multiple students
- [ ] Add database integration (SQLite/PostgreSQL)
- [ ] Deploy to cloud platform (Heroku, AWS, Azure)

## 👨‍💻 Developer

**[Your Name]**
- Course: [Your Course Name]
- Roll Number: [Your Roll Number]
- Department: [Your Department]
- College: [Your College Name]
- Academic Year: 2024-2025

## 📄 License

This project is developed as a Final Year Project for academic purposes.

## 🤝 Acknowledgments

- Course Instructor: [Instructor Name]
- Department of [Your Department]
- Special thanks to all who supported this project

## 📧 Contact

For queries or suggestions, please contact:
- Email: [your.email@example.com]
- GitHub: [your-github-username]

---

**Note**: This is an academic project developed for educational purposes. The model is trained on limited data and should be used for demonstration purposes only.
