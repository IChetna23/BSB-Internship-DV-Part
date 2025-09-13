import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

# Load data from CSV
df = pd.read_csv("indian_startups.csv", encoding='ISO-8859-1')
print(df.head())

# Basic data exploration

# 1. Startup Founding Trends by Year
plt.figure(figsize=(10, 5))
sns.histplot(df["founded_year"], bins=10, kde=True, color='skyblue')
plt.title("Startup Founding Trends by Year", fontsize=14)
plt.xlabel("Founded Year")
plt.ylabel("Number of Startups")
plt.grid(axis='y', linestyle='--', alpha=0.5)
plt.tight_layout()
plt.show()  # Startup creation peaked around 2015 
# Histogram shows the frequency of startups founded in each year.
# KDE line gives a smooth estimate of the density (trend).

# 2. Funding Stage Distribution
plt.figure(figsize=(8, 5))
sns.countplot( data=df, x="stage", order=df["stage"].value_counts().index.tolist(), palette="coolwarm")
plt.title("Funding Stage Distribution", fontsize=14)
plt.xlabel("Funding Stage")
plt.ylabel("Number of Startups")
plt.grid(axis='y', linestyle='--', alpha=0.4)
plt.tight_layout()
plt.show() 
# Most startups are in late funding stages, suggesting a concentration of more mature startups 
# Few startups are in very early stages. Series A being low suggests fewer early-stage startups were captured in this dataset.

# 3. Top startup cities in India
city_counts = df['location'].value_counts().reset_index()
city_counts.columns = ['City', 'Number of Startups']
top_cities = city_counts.head(10)
sns.set_style("whitegrid")
plt.figure(figsize=(12,6))
sns.barplot(data=top_cities, y='City', x='Number of Startups', palette='viridis')
plt.title('Top Startup Cities by Number of Startups', fontsize=16)
plt.xlabel('Number of Startups', fontsize=12)
plt.ylabel('City', fontsize=12)
for index, value in enumerate(top_cities['Number of Startups']):
    plt.text(value + 0.5, index, str(value), va='center')
plt.tight_layout()
plt.show()
# Bangalore leads by a significant margin, followed by Gurgaon and Mumbai

# 4. Top lead investors by number of rounds led
# Count how many times each lead investor appears
investor_counts = df['round_led_by'].value_counts().reset_index()
investor_counts.columns = ['Investor', 'Count']
# Take top 20 investors
top_investors = investor_counts.head(20)
# Create a heatmap-style DataFrame (for visual effect)
heatmap_data = top_investors.set_index('Investor').T  # transpose to make investors columns
# Set style
sns.set_style("whitegrid")
plt.figure(figsize=(12,4))
# Heatmap
sns.heatmap( heatmap_data, annot=True, fmt="d", cmap="YlGnBu", cbar_kws={'label': 'Number of Rounds Led'})
plt.title('Top Lead Investors by Number of Rounds Led', fontsize=16)
plt.yticks([])  # hide y-axis as it's just the header
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.show()
# Tiger Global Management leads by a significant margin, followed by Softbank Vision Fund and Insight Partners.

# 5. Years to Unicorn status
# Filter unicorns with valid numeric years
unicorns = df[df['time_to_unicorn'].notnull()]
# # Set style
sns.set_style("whitegrid")
plt.figure(figsize=(12,6))
# # Plot histogram
sns.histplot( data=unicorns, x='time_to_unicorn', bins=20, kde=True, color='skyblue')
# # Apply log scale on x-axis
plt.xscale('log')
plt.title('Distribution of Years to Unicorn Status (Log Scale)', fontsize=16)
plt.xlabel('Years to Unicorn (log scale)', fontsize=12)
plt.ylabel('Count / Density', fontsize=12)
plt.tight_layout()
plt.show()
# most commonly near 10 years to become unicorn

# 6. Stage vs. founded year boxplot
plt.figure(figsize=(12, 6))
sns.boxplot(data=df, x='founded_year', y='stage', order=df['stage'].value_counts().index.tolist(), palette='Set3')
plt.title('Stage vs. Founded Year', fontsize=16)
plt.xlabel('Founded Year', fontsize=12)
plt.ylabel('Funding Stage', fontsize=12)
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
# Series C and Late Stage startups tend to be founded in more recent years, indicating a trend of rapid growth and funding in the startup ecosystem.

# 7. Heatmap of location vs. funding stage
location_stage_counts = df.groupby(['location', 'stage']).size().unstack(fill_value=0)
plt.figure(figsize=(12, 6))
sns.heatmap(location_stage_counts, cmap='YlGnBu', annot=True, fmt='d')
plt.title('Heatmap of Location vs. Funding Stage', fontsize=16)
plt.xlabel('Funding Stage', fontsize=12)
plt.ylabel('Location', fontsize=12)
plt.tight_layout()
plt.show()
# Bangalore dominates across all funding stages, especially in later stages like Series C and Late Stage.
# Gurgaon and Mumbai also show strong presence, particularly in Series B and Series C stages.
