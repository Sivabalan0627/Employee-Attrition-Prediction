# 🚀 Employee Attrition Prediction System

## 📋 Project Overview

An intelligent web application that predicts employee attrition using Machine Learning algorithms. This system analyzes various employee attributes and provides predictions on whether an employee is likely to stay with the company or leave, helping HR departments make informed decisions about employee retention strategies.

## ✨ Features

- **🤖 ML-Powered Predictions**: Uses Decision Tree Algorithm for accurate predictions
- **🎨 Modern UI/UX**: Beautiful, responsive design with Bootstrap and custom CSS
- **📊 Comprehensive Data Collection**: Collects 14 key employee attributes
- **🔒 Secure Form Handling**: CSRF protection and input validation
- **📱 Mobile Responsive**: Works seamlessly on all devices
- **⚡ Real-time Processing**: Instant predictions with trained ML model

## 🛠️ Technology Stack

### Backend
- **Django 5.2.5** - Web framework
- **Python 3.13** - Programming language
- **SQLite** - Database

### Machine Learning
- **Scikit-learn** - ML library
- **Decision Tree Classifier** - Core algorithm
- **NumPy & Pandas** - Data processing
- **Pickle** - Model serialization

### Frontend
- **HTML5** - Structure
- **CSS3** - Styling with animations
- **Bootstrap 5.3** - Responsive framework
- **JavaScript** - Form validation

## 🎯 How It Works

1. **Data Collection**: Users input employee information through an intuitive form
2. **Feature Processing**: 14 key attributes are collected and processed
3. **ML Prediction**: Pre-trained Decision Tree model analyzes the data
4. **Result Display**: Shows prediction with beautiful success page
5. **Data Storage**: Input data is saved for future analysis

## 📊 Input Features

The system analyzes these employee attributes:

| Feature | Description | Range |
|---------|-------------|-------|
| Age | Employee age | 18-65 years |
| Business Travel | Travel frequency | Non-Travel, Rarely, Frequently |
| Department | Work department | HR, R&D, Sales |
| Distance from Home | Commute distance | 1-100 miles |
| Education Field | Field of study | Life Sciences, Medical, Marketing, etc. |
| Gender | Employee gender | Male, Female |
| Job Role | Position in company | 9 different roles |
| Job Satisfaction | Work satisfaction level | 1-5 scale |
| Marital Status | Personal status | Single, Married, Divorced |
| Monthly Income | Salary | $1000-$20000 |
| Companies Worked | Previous employers | 0-20 companies |
| Performance Rating | Work performance | 1-5 scale |
| Working Years | Total experience | 0-40 years |
| Years Since Promotion | Time since last promotion | 0-15 years |

## 🚀 Installation & Setup

### Prerequisites
- Python 3.8+
- pip (Python package installer)

### Step 1: Clone the Repository
```bash
git clone <your-repository-url>
cd emp_attri
```

### Step 2: Create Virtual Environment
```bash
python -m venv venv
# On Windows
venv\Scripts\activate
# On macOS/Linux
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Run Database Migrations
```bash
python manage.py migrate
```

### Step 5: Start Development Server
```bash
python manage.py runserver
```

### Step 6: Access Application
Open your browser and go to: `http://localhost:8000`

## 📁 Project Structure

```
emp_attri/
├── emp_attri/                 # Django project settings
│   ├── settings.py           # Project configuration
│   ├── urls.py               # Main URL routing
│   └── wsgi.py               # WSGI configuration
├── employee_attri/           # Main application
│   ├── views.py              # Business logic & ML integration
│   ├── models.py             # Database models
│   └── admin.py              # Admin interface
├── templates/                 # HTML templates
│   ├── index.html            # Main form page
│   └── success.html          # Results page
├── Ml_model.ipynb            # Jupyter notebook for ML training
├── decision_tree_model.pkl   # Trained ML model
├── emp attri.csv             # Training dataset
├── requirements.txt           # Python dependencies
└── manage.py                 # Django management script
```

## 🤖 Machine Learning Model

### Algorithm: Decision Tree Classifier
- **Accuracy**: 72.8% on test data
- **Training Data**: 1,470 employee records
- **Features**: 14 numerical and categorical attributes
- **Output**: Binary classification (Stay/Leave)

### Model Training Process
1. **Data Preprocessing**: Label encoding for categorical variables
2. **Feature Selection**: Removed irrelevant columns (DailyRate, EmployeeNumber, HourlyRate)
3. **Data Split**: 80% training, 20% testing
4. **Model Training**: Decision Tree Classifier with default parameters
5. **Model Persistence**: Saved as pickle file for web deployment

## 🎨 UI/UX Features

- **Responsive Design**: Works on all screen sizes
- **Modern Animations**: Smooth transitions and hover effects
- **Form Validation**: Real-time input validation
- **Beautiful Gradients**: Eye-catching color schemes
- **Interactive Elements**: Hover effects and smooth transitions

## 🔧 Customization

### Update Social Media Links
Edit the following URLs in `templates/index.html`:
```html
<a href="https://linkedin.com/in/your-profile">LinkedIn</a>
<a href="mailto:your-email@example.com">Email</a>
<a href="https://instagram.com/your-profile">Instagram</a>
```

### Modify ML Model
1. Update `Ml_model.ipynb` with new training data
2. Retrain the model
3. Replace `decision_tree_model.pkl` with new model

## 📈 Future Enhancements

- [ ] **Multiple ML Algorithms**: Random Forest, XGBoost, Neural Networks
- [ ] **Model Performance Metrics**: Confusion matrix, ROC curves
- [ ] **Feature Importance Analysis**: Understand key factors
- [ ] **User Authentication**: Secure user accounts
- [ ] **Data Visualization**: Charts and analytics dashboard
- [ ] **API Endpoints**: RESTful API for integration
- [ ] **Batch Processing**: Handle multiple predictions
- [ ] **Export Results**: PDF/Excel report generation

## 🐛 Troubleshooting

### Common Issues

1. **Port Already in Use**
   ```bash
   python manage.py runserver 8001  # Use different port
   ```

2. **Module Not Found Errors**
   ```bash
   pip install -r requirements.txt  # Reinstall dependencies
   ```

3. **Database Errors**
   ```bash
   python manage.py migrate  # Apply migrations
   ```

4. **ML Model Loading Issues**
   - Ensure `decision_tree_model.pkl` exists in project root
   - Check file permissions

## 📞 Support & Contact

- **LinkedIn**: [Your LinkedIn Profile]
- **Email**: [your-email@example.com]
- **Instagram**: [Your Instagram Profile]

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Django community for the excellent web framework
- Scikit-learn team for ML tools
- Bootstrap team for the responsive CSS framework
- All contributors and testers

---

**Made with ❤️ using Django & Machine Learning**

*Last updated: August 2025*
