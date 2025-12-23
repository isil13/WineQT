import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# this script performs Exploratory Data Analysis (EDA) on the WineQT dataset.
# the code is organized into functions for modularity and professional documentations.


def load_and_explore(WineQT.csv):
    """loads the dataset and displays initial structural information."""
    df = pd.read_csv('WineQT.csv')
    print("--- first 5 rows ---")
    print(df.head())
    print("\n--- data information ---")
    print(df.info())
    print("\n--- missing values ---")
    print(df.isnull().sum())
    return df

def clean_data(df):
    """removes the 'Id' column."""
    df_cleaned = df.drop('Id', axis=1)
    print("\n--- 'Id' column removed ---")
    print(f"New Shape: {df_cleaned.shape}")
    return df_cleaned

def perform_statistical_analysis(df):
    """performs statistical analysis."""
    print("\n--- statistical summary ---")
    print(df.describe())
    print("\n--- quality distribution ---")
    print(df["quality"].value_counts())
    
    quality_summary = df.groupby('quality').mean()
    print("\n--- quality summary ---")
    print(quality_summary)

def visualize_data(df):
    """visualizes the data."""
    # 1. quality count plot
    sns.countplot(x='quality', data=df)
    plt.title('Quality Distribution')
    plt.show()

    # 2. Histograms
    df.hist(bins=20, figsize=(15, 10))
    plt.suptitle('Feature Distributions')
    plt.show()

    # 3. Correlation Heatmap
    plt.figure(figsize=(12, 8))
    korelasyon = df.corr()
    sns.heatmap(korelasyon, annot=True, cmap='coolwarm', fmt='.2f')
    plt.title('Correlation Heatmap')
    plt.show()

    # 4. Boxplot - Volatile Acidity
    sns.boxplot(x='quality', y='volatile acidity', data=df)
    plt.title('Volatile Acidity by Quality')
    plt.show()

    # 5. Scatter Plot - Acidity vs pH
    plt.figure(figsize=(10, 6))
    sns.scatterplot(x='fixed acidity', y='pH', data=df)
    plt.title('Fixed Acidity vs pH Relationship')
    plt.show()

    # 6. Outlier Detection - Residual Sugar
    sns.boxplot(x=df['residual sugar'])
    plt.title('Residual Sugar Outliers')
    plt.show()

    # 7. Multivariate Analysis
    plt.figure(figsize=(10, 6))
    sns.scatterplot(x='alcohol', y='volatile acidity', hue='quality', data=df, palette='viridis')
    plt.title('Alcohol vs Volatile Acidity by Quality')
    plt.show()

    # 8. Pairplot
    selected_columns = ['alcohol', 'volatile acidity', 'citric acid', 'sulphates', 'quality']
    sns.pairplot(df[selected_columns], hue='quality', palette='viridis')
    plt.show()

if __name__ == "__main__":
    # main workflow
    df_raw = load_and_explore("WineQT.csv")
    df = clean_data(df_raw)
    perform_statistical_analysis(df)
    visualize_data(df)

visualize_data(df)