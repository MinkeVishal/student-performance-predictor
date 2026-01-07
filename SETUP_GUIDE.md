# 🚀 SETUP GUIDE
## Student Performance Prediction System

This guide will help you set up and run the Student Performance Prediction System on your local machine.

---

## 📋 Prerequisites

Before you begin, ensure you have the following installed:

- **Python 3.8 or higher** - [Download Python](https://www.python.org/downloads/)
- **pip** (Python package installer - comes with Python)
- **Git** (optional, for cloning) - [Download Git](https://git-scm.com/downloads)
- A **web browser** (Chrome, Firefox, Safari, or Edge)
- A **text editor** or **IDE** (VS Code, PyCharm, or Sublime Text)

---

## 🔧 Installation Steps

### Step 1: Download or Clone the Project

**Option A: Download ZIP**
1. Download the project as a ZIP file
2. Extract it to your desired location
3. Open terminal/command prompt in the extracted folder

**Option B: Clone with Git**
```bash
git clone <repository-url>
cd Student_Performance_Project
```

### Step 2: Verify Python Installation

Check if Python is installed:

**Windows:**
```bash
python --version
```

**Mac/Linux:**
```bash
python3 --version
```

You should see something like: `Python 3.8.x` or higher

### Step 3: Create Virtual Environment (Recommended)

Creating a virtual environment keeps your project dependencies isolated.

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**Mac/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

You'll see `(venv)` in your terminal when activated.

### Step 4: Install Required Packages

With the virtual environment activated, install dependencies:

```bash
pip install -r requirements.txt
```

This will install:
- Flask (web framework)
- scikit-learn (machine learning)
- pandas (data manipulation)
- numpy (numerical computing)
- matplotlib (visualization)
- seaborn (statistical visualization)

**Note:** Installation may take 2-5 minutes depending on your internet speed.

### Step 5: Verify Model File

Ensure `model.pkl` exists in the project directory. If not, you need to train the model first:

1. Open Jupyter Notebook:
   ```bash
   jupyter notebook
   ```
2. Open `student_performance.ipynb`
3. Run all cells (Cell → Run All)
4. This will generate `model.pkl`

---

## ▶️ Running the Application

### Start the Flask Server

In the project directory with virtual environment activated:

```bash
python app.py
```

You should see output like:
```
 * Serving Flask app 'app'
 * Debug mode: on
 * Running on http://127.0.0.1:5000
```

### Access the Application

1. Open your web browser
2. Navigate to: **http://127.0.0.1:5000** or **http://localhost:5000**
3. You should see the Student Performance Prediction interface

### Stop the Server

Press `Ctrl + C` in the terminal to stop the server.

### Deactivate Virtual Environment

When done:
```bash
deactivate
```

---

## 🧪 Testing the Application

### Sample Test Cases

Try these inputs to test the system:

**Test Case 1: Expected PASS**
- Study Hours: 8
- Attendance: 85
- Previous Score: 80
- Expected Result: ✅ PASS

**Test Case 2: Expected FAIL**
- Study Hours: 2
- Attendance: 40
- Previous Score: 35
- Expected Result: ❌ FAIL

**Test Case 3: Borderline**
- Study Hours: 5
- Attendance: 65
- Previous Score: 55
- Expected Result: Check prediction

---

## 🐛 Troubleshooting

### Problem: "Python not recognized"

**Solution:**
- Reinstall Python and check "Add Python to PATH" during installation
- Or manually add Python to system PATH

### Problem: "ModuleNotFoundError"

**Solution:**
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### Problem: "Port 5000 already in use"

**Solution:**
- Change the port in `app.py`:
```python
if __name__ == "__main__":
    app.run(debug=True, port=5001)  # Use different port
```

### Problem: "model.pkl not found"

**Solution:**
- Run the Jupyter notebook to generate the model
- Or ensure `model.pkl` is in the project root directory

### Problem: Dependencies installation fails

**Solution:**
```bash
pip install --upgrade pip setuptools wheel
pip install -r requirements.txt
```

### Problem: "Address already in use" on Mac/Linux

**Solution:**
```bash
lsof -i :5000
kill -9 <PID>
```

---

## 📁 Project Structure Explanation

```
Student_Performance_Project/
│
├── app.py                      # Flask web application (main file)
├── model.pkl                   # Trained machine learning model
├── student_data.csv           # Training dataset
├── student_performance.ipynb  # ML development notebook
├── requirements.txt           # Python dependencies
├── README.md                  # Project documentation
├── PROJECT_REPORT.md          # Detailed project report
├── SETUP_GUIDE.md            # This file
│
└── templates/
    └── index.html            # Web interface HTML file
```

---

## 🔄 Development Workflow

### Making Changes to the Model

1. Open `student_performance.ipynb`
2. Modify the code or data
3. Run all cells
4. New `model.pkl` will be generated
5. Restart Flask server to use new model

### Making Changes to the Web Interface

1. Edit `templates/index.html` for frontend changes
2. Edit `app.py` for backend logic changes
3. Save the files
4. Refresh browser (Flask auto-reloads in debug mode)

### Adding New Features

1. Update the HTML form in `index.html`
2. Modify the prediction route in `app.py`
3. Retrain model with new features in notebook
4. Test thoroughly

---

## 📦 Deployment Options

### Local Network Access

To access from other devices on your network:

```python
if __name__ == "__main__":
    app.run(debug=True, host='0.0.0.0', port=5000)
```

Then access using: `http://<your-ip>:5000`

### Production Deployment

For production deployment, consider:

1. **Heroku**: Free tier available
2. **PythonAnywhere**: Great for beginners
3. **AWS EC2**: More control and scalability
4. **Google Cloud**: Good integration options
5. **Azure**: Microsoft ecosystem

**Important for Production:**
- Set `debug=False`
- Use production WSGI server (Gunicorn)
- Implement proper security measures
- Add database for persistence

---

## 🔐 Security Notes

For production deployment:

1. **Never** commit sensitive data
2. Use environment variables for secrets
3. Implement input validation
4. Add CSRF protection
5. Use HTTPS
6. Implement rate limiting
7. Add authentication if needed

---

## 📚 Additional Resources

### Learning Resources

- [Flask Documentation](https://flask.palletsprojects.com/)
- [Scikit-learn Documentation](https://scikit-learn.org/)
- [Python Tutorial](https://docs.python.org/3/tutorial/)

### Useful Commands

```bash
# Check installed packages
pip list

# Update a specific package
pip install --upgrade flask

# Create requirements.txt from current environment
pip freeze > requirements.txt

# Clear Python cache
find . -type d -name "__pycache__" -exec rm -r {} +
```

---

## 💡 Tips for Success

1. **Always use virtual environment** - Keeps dependencies clean
2. **Test frequently** - Run after each change
3. **Read error messages** - They usually tell you what's wrong
4. **Keep backups** - Save your work regularly
5. **Document changes** - Comment your code
6. **Start simple** - Get basic version working first

---

## 🆘 Getting Help

If you encounter issues:

1. **Check error messages carefully**
2. **Google the error** - Often solutions exist
3. **Check Stack Overflow**
4. **Review Flask/scikit-learn documentation**
5. **Ask your instructor or peers**

---

## ✅ Quick Start Checklist

- [ ] Python 3.8+ installed
- [ ] Project downloaded/cloned
- [ ] Virtual environment created and activated
- [ ] Dependencies installed (`pip install -r requirements.txt`)
- [ ] `model.pkl` exists in project directory
- [ ] Flask server starts without errors
- [ ] Can access application in browser
- [ ] Test prediction works

---

## 🎓 Final Notes

This project demonstrates:
- Machine Learning fundamentals
- Web application development
- Full-stack integration
- Professional project structure

**Good luck with your Final Year Project!** 🚀

For questions or issues, refer to the main README.md or PROJECT_REPORT.md files.

---

*Last Updated: December 23, 2025*
