# ============================================================
# CodeAlpha Data Analytics Internship
# Task 2: Exploratory Data Analysis (EDA)
# Task 3: Data Visualization
# Dataset: Titanic
# ============================================================

# ---------- 1. Import Libraries ----------
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Settings
sns.set_theme(style='whitegrid', palette='muted')
plt.rcParams['figure.figsize'] = (10, 5)
os.makedirs('output_charts', exist_ok=True)

print("=" * 50)
print("  Titanic EDA & Visualization — CodeAlpha")
print("=" * 50)

# ---------- 2. Load Dataset ----------
df = sns.load_dataset('titanic')
print(f"\n✅ Dataset loaded: {df.shape[0]} rows, {df.shape[1]} columns")

# ---------- 3. Basic Info ----------
print("\n--- Column Names ---")
print(df.columns.tolist())

print("\n--- Data Types ---")
print(df.dtypes)

print("\n--- First 5 Rows ---")
print(df.head())

print("\n--- Basic Statistics ---")
print(df.describe())

# ---------- 4. Missing Values ----------
print("\n--- Missing Values ---")
missing = pd.DataFrame({
    'Missing Count': df.isnull().sum(),
    'Missing %': (df.isnull().sum() / len(df) * 100).round(2)
})
print(missing[missing['Missing Count'] > 0])

# Fix missing values
df['age'].fillna(df['age'].median(), inplace=True)
df['embarked'].fillna(df['embarked'].mode()[0], inplace=True)
df.drop(columns=['deck'], inplace=True)
print("\n✅ Missing values handled!")

# ============================================================
# CHARTS
# ============================================================

# ---------- Chart 1: Missing Value Heatmap ----------
fig, ax = plt.subplots(figsize=(12, 4))
sns.heatmap(df.isnull(), cbar=False, cmap='viridis', yticklabels=False, ax=ax)
ax.set_title('Missing Values Heatmap (Before Cleaning)', fontsize=14, fontweight='bold')
plt.tight_layout()
plt.savefig('output_charts/01_missing_values_heatmap.png', dpi=150)
plt.close()
print("✅ Chart 1 saved: Missing Values Heatmap")

# ---------- Chart 2: Survival Count & Pie ----------
fig, axes = plt.subplots(1, 2, figsize=(12, 5))
df['survived'].value_counts().plot(kind='bar', ax=axes[0],
    color=['#e74c3c', '#2ecc71'], edgecolor='black')
axes[0].set_title('Survival Count', fontsize=13)
axes[0].set_xticklabels(['Did Not Survive', 'Survived'], rotation=0)
axes[0].set_ylabel('Number of Passengers')

df['survived'].value_counts().plot(kind='pie', ax=axes[1],
    labels=['Did Not Survive', 'Survived'],
    autopct='%1.1f%%', colors=['#e74c3c', '#2ecc71'], startangle=90)
axes[1].set_title('Survival Percentage', fontsize=13)
axes[1].set_ylabel('')
plt.suptitle('Overall Survival on the Titanic', fontsize=15, fontweight='bold')
plt.tight_layout()
plt.savefig('output_charts/02_survival_overview.png', dpi=150)
plt.close()
print("✅ Chart 2 saved: Survival Overview")

# ---------- Chart 3: Age Distribution ----------
plt.figure(figsize=(10, 5))
sns.histplot(df['age'], bins=30, kde=True, color='steelblue')
plt.axvline(df['age'].median(), color='red', linestyle='--',
            label=f'Median Age: {df["age"].median():.1f}')
plt.title('Age Distribution of Passengers', fontsize=14, fontweight='bold')
plt.xlabel('Age')
plt.ylabel('Count')
plt.legend()
plt.tight_layout()
plt.savefig('output_charts/03_age_distribution.png', dpi=150)
plt.close()
print("✅ Chart 3 saved: Age Distribution")

# ---------- Chart 4: Passenger Class ----------
plt.figure(figsize=(7, 5))
sns.countplot(data=df, x='pclass', palette='Blues_d', order=[1, 2, 3])
plt.title('Passenger Class Distribution', fontsize=14, fontweight='bold')
plt.xlabel('Passenger Class (1=First, 2=Second, 3=Third)')
plt.ylabel('Count')
plt.tight_layout()
plt.savefig('output_charts/04_passenger_class.png', dpi=150)
plt.close()
print("✅ Chart 4 saved: Passenger Class")

# ---------- Chart 5: Survival by Gender ----------
plt.figure(figsize=(7, 5))
sns.countplot(data=df, x='sex', hue='survived', palette=['#e74c3c', '#2ecc71'])
plt.title('Survival by Gender', fontsize=14, fontweight='bold')
plt.xlabel('Gender')
plt.ylabel('Count')
plt.legend(title='Survived', labels=['No', 'Yes'])
plt.tight_layout()
plt.savefig('output_charts/05_survival_by_gender.png', dpi=150)
plt.close()
print("✅ Chart 5 saved: Survival by Gender")

# ---------- Chart 6: Survival by Class ----------
plt.figure(figsize=(7, 5))
sns.countplot(data=df, x='pclass', hue='survived', palette=['#e74c3c', '#2ecc71'])
plt.title('Survival by Passenger Class', fontsize=14, fontweight='bold')
plt.xlabel('Passenger Class')
plt.ylabel('Count')
plt.legend(title='Survived', labels=['No', 'Yes'])
plt.tight_layout()
plt.savefig('output_charts/06_survival_by_class.png', dpi=150)
plt.close()
print("✅ Chart 6 saved: Survival by Class")

# ---------- Chart 7: Age by Survival (KDE) ----------
plt.figure(figsize=(10, 5))
sns.kdeplot(data=df, x='age', hue='survived', fill=True,
            palette=['#e74c3c', '#2ecc71'], alpha=0.5)
plt.title('Age Distribution by Survival', fontsize=14, fontweight='bold')
plt.xlabel('Age')
plt.legend(title='Survived', labels=['No', 'Yes'])
plt.tight_layout()
plt.savefig('output_charts/07_age_by_survival.png', dpi=150)
plt.close()
print("✅ Chart 7 saved: Age by Survival")

# ---------- Chart 8: Fare by Class (Boxplot) ----------
plt.figure(figsize=(9, 5))
sns.boxplot(data=df, x='pclass', y='fare', palette='Set2')
plt.title('Fare Distribution by Passenger Class', fontsize=14, fontweight='bold')
plt.xlabel('Passenger Class')
plt.ylabel('Fare (£)')
plt.tight_layout()
plt.savefig('output_charts/08_fare_by_class.png', dpi=150)
plt.close()
print("✅ Chart 8 saved: Fare by Class")

# ---------- Chart 9: Survival by Class & Gender ----------
plt.figure(figsize=(10, 5))
sns.barplot(data=df, x='pclass', y='survived', hue='sex', palette='Set1')
plt.title('Survival Rate by Class and Gender', fontsize=14, fontweight='bold')
plt.xlabel('Passenger Class')
plt.ylabel('Survival Rate')
plt.legend(title='Gender')
plt.tight_layout()
plt.savefig('output_charts/09_survival_class_gender.png', dpi=150)
plt.close()
print("✅ Chart 9 saved: Survival by Class & Gender")

# ---------- Chart 10: Correlation Heatmap ----------
plt.figure(figsize=(10, 6))
numeric_cols = df.select_dtypes(include=np.number)
corr = numeric_cols.corr()
sns.heatmap(corr, annot=True, fmt='.2f', cmap='coolwarm',
            linewidths=0.5, square=True)
plt.title('Correlation Heatmap', fontsize=14, fontweight='bold')
plt.tight_layout()
plt.savefig('output_charts/10_correlation_heatmap.png', dpi=150)
plt.close()
print("✅ Chart 10 saved: Correlation Heatmap")

# ---------- Print Key Insights ----------
print("\n" + "=" * 50)
print("  KEY INSIGHTS")
print("=" * 50)
print(f"\n1. Overall survival rate: {df['survived'].mean():.1%}")
print("\n2. Survival rate by gender:")
print(df.groupby('sex')['survived'].mean().map('{:.1%}'.format).to_string())
print("\n3. Survival rate by class:")
print(df.groupby('pclass')['survived'].mean().map('{:.1%}'.format).to_string())
print("\n4. Average age of survivors vs non-survivors:")
print(df.groupby('survived')['age'].mean().round(1).to_string())
print("\n✅ All charts saved in 'output_charts/' folder!")
print("=" * 50)
