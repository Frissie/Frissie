from django.shortcuts import render


# Create your views here.
def home(request):
    context = {
        "name": "Raf Blanckaert",
        "title": "Data Scientist & Developer",
        "intro": "I transform raw data into actionable insights using machine learning, statistical analysis, and scalable data pipelines.",
        "about_long": (
            "I work across the full data science lifecycle, from exploratory data analysis and data cleaning "
            "to building and evaluating predictive models. My experience includes tree-based models such as "
            "XGBoost, linear models like ridge regression, and neural networks using Keras. "
            "I am currently expanding my deep learning expertise with PyTorch. "
            "I also have experience working with SQL Server, PostgreSQL, and SQLite."
        ),
        "skills": {
            "Data Analysis & Preparation": [
                "Exploratory Data Analysis (EDA)",
                "Data Cleaning & Missing Value Handling",
                "Feature Engineering",
                "Data Visualization – Matplotlib, Seaborn, Power BI",
            ],
            "Machine Learning & Modeling": [
                "Machine Learning Pipelines",
                "Tree-Based Models – XGBoost, CatBoost,...",
                "Linear Models – Ridge, Lasso",
                "Neural Networks – Keras, TensorFlow",
                "Deep Learning – PyTorch",
            ],
            "Programming & Tools": [
                "Python – Pandas, NumPy, scikit-learn",
                "SQL – SQL Server, PostgreSQL, SQLite",
            ],
        },
        "projects": [
            {
                "title": "Kaggle Competitions",
                "description": "Worked on multiple predictive modeling competitions...",
                "tech": "Python, scikit-learn, XGBoost",
                "link": "https://kaggle.com/frissie",
            }
        ],
        "libraries": [
            {
                "title": "penwings",
                "description": (
                    "A Python library to streamline data preprocessing and machine learning "
                    "pipelines, making experimentation and reuse easier across projects."
                ),
                "tech": "Python, Packaging, Pandas",
                "link": "https://github.com/frissie/penwings",
            }
        ],
        "email": "R.Blanckaert@outlook.com",
        "github": "https://github.com/frissie",
        "linkedin": "https://www.linkedin.com/in/raf-blanckaert-391367208/",
        "year": 2026,
    }

    return render(request, "core/home.html", context)
