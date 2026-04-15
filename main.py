# water_backend.py

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Step 1: Load the CSV file
file_path = "daily_water_consumption.csv"  # Change to your CSV file path
df = pd.read_csv(file_path)

# Step 2: Explore the dataset
print("First 5 rows of the dataset:")
print(df.head())
print("\nDataset info:")
print(df.info())
print("\nSummary statistics:")
print(df.describe())
print("\nMissing values per column:")
print(df.isnull().sum())

# Step 3: Clean the data
# Drop rows with missing values
df = df.dropna()

# Step 4: Data analysis

# Convert 'Date' to datetime if needed
df['Date'] = pd.to_datetime(df['Date'], errors='coerce')

# Total water consumption per day
if 'Date' in df.columns and 'Water_Consumed_Liters' in df.columns:
    daily_consumption = df.groupby('Date')['Water_Consumed_Liters'].sum()
    print("\nTotal water consumption per day:")
    print(daily_consumption)
else:
    print("\nColumns 'Date' or 'Water_Consumed_Liters' not found.")

# Average water consumption by City
if 'City' in df.columns and 'Water_Consumed_Liters' in df.columns:
    avg_city = df.groupby('City')['Water_Consumed_Liters'].mean()
    print("\nAverage water consumption per City:")
    print(avg_city)
else:
    print("\nColumns 'City' or 'Water_Consumed_Liters' not found.")

# Average water consumption by Activity_Level
if 'Activity_Level' in df.columns and 'Water_Consumed_Liters' in df.columns:
    avg_activity = df.groupby('Activity_Level')['Water_Consumed_Liters'].mean()
    print("\nAverage water consumption per Activity Level:")
    print(avg_activity)
else:
    print("\nColumns 'Activity_Level' or 'Water_Consumed_Liters' not found.")

# Step 5: Visualization
sns.set(style="whitegrid")

# Line plot of total water consumption per day
if 'Date' in df.columns and 'Water_Consumed_Liters' in df.columns:
    plt.figure(figsize=(12,6))
    sns.lineplot(x=daily_consumption.index, y=daily_consumption.values)
    plt.title("Total Water Consumption per Day")
    plt.xlabel("Date")
    plt.ylabel("Water Consumed (Liters)")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

# Bar plot of average consumption by City
if 'City' in df.columns and 'Water_Consumed_Liters' in df.columns:
    plt.figure(figsize=(10,6))
    sns.barplot(x=avg_city.index, y=avg_city.values)
    plt.title("Average Water Consumption per City")
    plt.xlabel("City")
    plt.ylabel("Average Water Consumed (Liters)")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

# Bar plot of average consumption by Activity_Level
if 'Activity_Level' in df.columns and 'Water_Consumed_Liters' in df.columns:
    plt.figure(figsize=(10,6))
    sns.barplot(x=avg_activity.index, y=avg_activity.values)
    plt.title("Average Water Consumption by Activity Level")
    plt.xlabel("Activity Level")
    plt.ylabel("Average Water Consumed (Liters)")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

# Step 6: Save cleaned data (optional)
df.to_csv("processed_water_consumption.csv", index=False)
print("\nCleaned data saved as 'processed_water_consumption.csv'.")