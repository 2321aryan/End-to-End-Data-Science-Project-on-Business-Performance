import pandas as pd
import numpy as np
import os

def load_data(filepath):
    """
    Load the Superstore dataset from CSV.
    
    Args:
        filepath (str): Path to the CSV file.
        
    Returns:
        pd.DataFrame: Loaded DataFrame.
    """
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"File not found at {filepath}. Please ensure 'Sample - Superstore.csv' is in 'data/raw/'.")
    
    try:
        # Try default encoding first, then latin1 if it fails
        df = pd.read_csv(filepath, encoding='utf-8')
    except UnicodeDecodeError:
        df = pd.read_csv(filepath, encoding='latin1')
        
    return df

def clean_data(df):
    """
    Clean the dataset: handle missing values, duplicates, and correct data types.
    
    Args:
        df (pd.DataFrame): Raw DataFrame.
        
    Returns:
        pd.DataFrame: Cleaned DataFrame.
    """
    # Drop duplicates
    df = df.drop_duplicates()
    
    # Standardize column names (optional, but good practice)
    # df.columns = [c.lower().replace(' ', '_').replace('-', '_') for c in df.columns]
    
    # Convert dates
    # Assuming standard columns: 'Order Date', 'Ship Date'
    date_cols = ['Order Date', 'Ship Date']
    for col in date_cols:
        if col in df.columns:
            df[col] = pd.to_datetime(df[col])
            
    return df

def feature_engineering(df):
    """
    Create new features for analysis.
    
    Args:
        df (pd.DataFrame): Cleaned DataFrame.
        
    Returns:
        pd.DataFrame: DataFrame with new features.
    """
    if 'Order Date' in df.columns:
        df['Year'] = df['Order Date'].dt.year
        df['Month'] = df['Order Date'].dt.month
        df['Month_Name'] = df['Order Date'].dt.month_name()
        df['Year_Month'] = df['Order Date'].dt.to_period('M')
        
    # Profit Margin
    if 'Sales' in df.columns and 'Profit' in df.columns:
        # Avoid division by zero
        df['Profit_Margin'] = df.apply(lambda x: (x['Profit'] / x['Sales']) * 100 if x['Sales'] != 0 else 0, axis=1)
        
    return df

def process_pipeline(filepath):
    """
    End-to-end data processing pipeline.
    """
    print("Loading data...")
    df = load_data(filepath)
    
    print("Cleaning data...")
    df = clean_data(df)
    
    print("Engineering features...")
    df = feature_engineering(df)
    
    return df
