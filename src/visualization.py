import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

# Set global style
def set_style():
    sns.set_style("whitegrid")
    plt.rcParams['figure.figsize'] = (12, 6)
    plt.rcParams['font.size'] = 12
    plt.rcParams['axes.titlesize'] = 16
    plt.rcParams['axes.labelsize'] = 14

def plot_sales_trend(df):
    """Plot monthly sales trend."""
    monthly_sales = df.groupby('Year_Month')['Sales'].sum()
    monthly_sales.index = monthly_sales.index.astype(str)
    
    plt.figure(figsize=(14, 6))
    plt.plot(monthly_sales.index, monthly_sales.values, marker='o', linestyle='-', color='#1f77b4', linewidth=2)
    plt.title('Total Sales Trend Over Time', fontweight='bold')
    plt.xlabel('Month')
    plt.ylabel('Sales ($)')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

def plot_category_performance(df):
    """Plot Sales and Profit by Category."""
    cat_group = df.groupby('Category')[['Sales', 'Profit']].sum().reset_index()
    
    fig, axes = plt.subplots(1, 2, figsize=(15, 6))
    
    # Sales
    sns.barplot(data=cat_group, x='Category', y='Sales', ax=axes[0], palette='viridis')
    axes[0].set_title('Total Sales by Category')
    axes[0].set_ylabel('Sales')
    
    # Profit
    sns.barplot(data=cat_group, x='Category', y='Profit', ax=axes[1], palette='magma')
    axes[1].set_title('Total Profit by Category')
    axes[1].set_ylabel('Profit')
    
    plt.tight_layout()
    plt.show()

def plot_correlation_heatmap(df):
    """Plot correlation heatmap for numeric columns."""
    numeric_cols = df.select_dtypes(include=['float64', 'int64'])
    corr = numeric_cols.corr()
    
    plt.figure(figsize=(10, 8))
    sns.heatmap(corr, annot=True, cmap='coolwarm', fmt=".2f", linewidths=0.5)
    plt.title('Correlation Matrix')
    plt.show()

def plot_regional_performance(df):
    """Plot Sales by Region."""
    region_sales = df.groupby('Region')['Sales'].sum().sort_values(ascending=False).reset_index()
    
    plt.figure(figsize=(10, 6))
    sns.barplot(data=region_sales, x='Region', y='Sales', palette='Blues_r')
    plt.title('Total Sales by Region')
    plt.ylabel('Sales')
    plt.show()

def plot_segment_profit(df):
    """Plot Profit by Customer Segment."""
    seg_profit = df.groupby('Segment')['Profit'].sum().reset_index()
    
    plt.figure(figsize=(8, 6))
    plt.pie(seg_profit['Profit'], labels=seg_profit['Segment'], autopct='%1.1f%%', startangle=140, colors=sns.color_palette("pastel"))
    plt.title('Profit Distribution by Customer Segment')
    plt.show()
