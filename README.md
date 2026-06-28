# 🚢 Titanic — EDA & Data Visualization

**CodeAlpha Data Analytics Internship**
**Tasks:** Task 2 (EDA) + Task 3 (Data Visualization)

---

## 📌 Project Overview

This project performs **Exploratory Data Analysis (EDA)** and **Data Visualization** on the famous Titanic dataset. The goal is to uncover patterns in passenger survival based on factors like gender, age, class, and fare.

---

## 📁 Project Structure

```
CodeAlpha_EDA_Visualization/
│
├── Titanic_EDA_Visualization.ipynb   ← Main Jupyter Notebook (run this!)
├── titanic_analysis.py               ← Standalone Python script
├── requirements.txt                  ← Python libraries needed
└── README.md                         ← Project documentation
```

---

## 📊 Dataset

- **Name:** Titanic Passenger Dataset
- **Source:** Built-in Seaborn dataset (no download needed)
- **Rows:** 891 passengers
- **Key Columns:** survived, pclass, sex, age, fare, embarked

---

## 🔍 What's Covered

### Task 2 — Exploratory Data Analysis
- ✅ Dataset shape, data types, and structure
- ✅ Statistical summary (mean, median, std)
- ✅ Missing value detection and handling
- ✅ Distribution of key variables
- ✅ Correlation analysis

### Task 3 — Data Visualization
- ✅ Survival count bar chart & pie chart
- ✅ Age distribution histogram with KDE
- ✅ Passenger class bar chart
- ✅ Survival by gender (grouped bar chart)
- ✅ Survival by class (grouped bar chart)
- ✅ Age vs survival KDE plot
- ✅ Fare distribution boxplot by class
- ✅ Survival rate by class & gender (multi-variable bar chart)
- ✅ Correlation heatmap
- ✅ Pairplot of key variables

---

## 💡 Key Insights

| Factor | Finding |
|--------|---------|
| **Overall Survival Rate** | Only ~38% of passengers survived |
| **Gender** | Women: ~74% survival vs Men: ~19% |
| **Passenger Class** | 1st class: ~63% vs 3rd class: ~24% |
| **Age** | Children had slightly higher survival rates |
| **Fare** | Higher fares (1st class) linked to higher survival |

**Conclusion:** Survival was strongly influenced by gender, class, and age — reflecting the "women and children first" policy and social inequalities of the era.

---

## 🚀 How to Run

### Option 1: Google Colab (Recommended — No Setup Needed)
1. Go to [colab.research.google.com](https://colab.research.google.com)
2. Click **File → Upload Notebook**
3. Upload `Titanic_EDA_Visualization.ipynb`
4. Click **Runtime → Run All**

### Option 2: Local Python
```bash
pip install -r requirements.txt
python titanic_analysis.py
```

---

## 🛠 Tools & Libraries

| Tool | Purpose |
|------|---------|
| Python 3 | Programming language |
| Pandas | Data loading & manipulation |
| NumPy | Numerical operations |
| Matplotlib | Chart creation |
| Seaborn | Statistical visualizations |
| Google Colab | Cloud notebook environment |

---

## 👤 Intern Details

- **Internship:** CodeAlpha Data Analytics
- **Tasks Completed:** Task 2 (EDA) + Task 3 (Data Visualization)
- **GitHub Repo:** CodeAlpha_EDA_Visualization
