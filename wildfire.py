import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the dataset
file_path = "/home/mountcliff/Downloads/archive(1)/California Wildfire Damage.csv"
df = pd.read_csv(file_path)

# Convert Date column to datetime format
df["Date"] = pd.to_datetime(df["Date"])

# Extract Year for aggregation
df["Year"] = df["Date"].dt.year

# 1. Time Series Plot of Total Area Burned Per Year
area_burned_per_year = df.groupby("Year")["Area_Burned (Acres)"].sum()
plt.figure(figsize=(10, 5))
plt.plot(area_burned_per_year.index, area_burned_per_year.values, marker='o', linestyle='-')
plt.xlabel("Year")
plt.ylabel("Total Area Burned (Acres)")
plt.title("Total Area Burned Per Year in California Wildfires")
plt.grid(True)
plt.show()

# 2. Correlation Heatmap of Wildfire Damage Factors
correlation_matrix = df[["Area_Burned (Acres)", "Homes_Destroyed", "Businesses_Destroyed", 
                         "Vehicles_Damaged", "Injuries", "Fatalities", "Estimated_Financial_Loss (Million $)"]].corr()
plt.figure(figsize=(8, 6))
sns.heatmap(correlation_matrix, annot=True, cmap="coolwarm", fmt=".2f", linewidths=0.5)
plt.title("Correlation Heatmap of Wildfire Damage Factors")
plt.show()

# 3. Bar Chart of the Most Affected Locations
top_locations = df.groupby("Location")["Area_Burned (Acres)"].sum().sort_values(ascending=False).head(10)
plt.figure(figsize=(10, 5))
sns.barplot(x=top_locations.index, y=top_locations.values)
plt.xlabel("Location")
plt.ylabel("Total Area Burned (Acres)")
plt.title("Top 10 Most Affected Locations by Area Burned")
plt.xticks(rotation=45)
plt.show()

# 4. Stacked Bar Chart of Homes and Businesses Destroyed Per Year
homes_businesses_per_year = df.groupby("Year")[["Homes_Destroyed", "Businesses_Destroyed"]].sum()
homes_businesses_per_year.plot(kind="bar", stacked=True, figsize=(10, 5))
plt.xlabel("Year")
plt.ylabel("Number of Properties Destroyed")
plt.title("Homes and Businesses Destroyed Per Year")
plt.legend(title="Type")
plt.xticks(rotation=45)
plt.show()

# 5. Pie Chart of Wildfire Causes
cause_counts = df["Cause"].value_counts()
plt.figure(figsize=(8, 8))
plt.pie(cause_counts, labels=cause_counts.index, autopct="%1.1f%%", startangle=140, colors=sns.color_palette("pastel"))
plt.title("Proportion of Wildfire Causes")
plt.show()

# 6. Scatter Plot of Area Burned vs. Financial Loss
plt.figure(figsize=(8, 6))
sns.scatterplot(x=df["Area_Burned (Acres)"], y=df["Estimated_Financial_Loss (Million $)"], alpha=0.7)
plt.xlabel("Area Burned (Acres)")
plt.ylabel("Estimated Financial Loss (Million $)")
plt.title("Area Burned vs. Financial Loss")
plt.grid(True)
plt.show()

# 7. Box Plot of Fatalities by Wildfire Cause
plt.figure(figsize=(8, 6))
sns.boxplot(x=df["Cause"], y=df["Fatalities"])
plt.xlabel("Wildfire Cause")
plt.ylabel("Fatalities")
plt.title("Fatalities by Wildfire Cause")
plt.xticks(rotation=45)
plt.show()