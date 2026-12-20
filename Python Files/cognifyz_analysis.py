import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Load Dataset
df = pd.read_csv("Dataset/Dataset .csv")

# Dataset Overview
print("========== DATASET OVERVIEW ==========")
print("Shape:", df.shape)

print("\nFirst 5 Records:")
print(df.head())

print("\nColumn Names:")
print(df.columns.tolist())

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Records:", df.duplicated().sum())

print("\nData Types:")
print(df.dtypes)
# DATA CLEANING

print("\n========== DATA CLEANING ==========")

# Handle missing values
df['Cuisines'] = df['Cuisines'].fillna('Unknown')

# Remove duplicate records
df.drop_duplicates(inplace=True)

# Verify cleaned dataset
print("\nMissing Values After Cleaning:")
print(df.isnull().sum().sum())

print("\nDuplicate Records After Cleaning:")
print(df.duplicated().sum())

print("\nFinal Dataset Shape:", df.shape)

# Save cleaned dataset
df.to_csv("Dataset/cognifyz_cleaned.csv", index=False)

print("\nCleaned Dataset Saved Successfully!")
# LEVEL 1 - TASK 1: TOP CUISINES

print("\n========== TOP 3 CUISINES ==========")

# Count cuisine occurrences
cuisine_counts = df['Cuisines'].dropna().str.split(', ').explode().value_counts()

# Find top 3 cuisines
top_3_cuisines = cuisine_counts.head(3)

# Calculate percentages
cuisine_percentage = (top_3_cuisines / len(df)) * 100

# Display results
result = pd.DataFrame({
    'Cuisine': top_3_cuisines.index,
    'Restaurant Count': top_3_cuisines.values,
    'Percentage': cuisine_percentage.values
})

print(result)

# Visualization
plt.figure(figsize=(9, 5))
sns.barplot(data=result, x='Cuisine', y='Restaurant Count')

plt.title('Top 3 Most Common Cuisines')
plt.xlabel('Cuisine')
plt.ylabel('Number of Restaurants')
plt.tight_layout()

plt.savefig('Visualizations/top_3_cuisines.png')
plt.show()
# LEVEL 1 - TASK 2: CITY ANALYSIS

print("\n========== CITY ANALYSIS ==========")

# Count restaurants in each city
city_counts = df['City'].value_counts()

print("\nTop 10 Cities by Restaurant Count:")
print(city_counts.head(10))

# Average rating for each city
city_ratings = df.groupby('City')['Aggregate rating'].mean()

print("\nTop 10 Cities by Average Rating:")
print(city_ratings.sort_values(ascending=False).head(10))

# Visualization
plt.figure(figsize=(12, 6))

sns.barplot(
    x=city_counts.head(10).values,
    y=city_counts.head(10).index
)

plt.title('Top 10 Cities by Restaurant Count')
plt.xlabel('Number of Restaurants')
plt.ylabel('City')
plt.tight_layout()

plt.savefig('Visualizations/top_10_cities.png')
plt.show()
# LEVEL 1 - TASK 3: PRICE RANGE DISTRIBUTION

print("\n========== PRICE RANGE DISTRIBUTION ==========")

# Count restaurants in each price range
price_counts = df['Price range'].value_counts().sort_index()

print("\nRestaurant Count by Price Range:")
print(price_counts)

# Calculate percentage distribution
price_percentage = (price_counts / len(df)) * 100

print("\nPercentage Distribution:")
print(price_percentage.round(2))

# Visualization
plt.figure(figsize=(8, 5))

sns.countplot(data=df, x='Price range')

plt.title('Restaurant Price Range Distribution')
plt.xlabel('Price Range')
plt.ylabel('Number of Restaurants')

plt.tight_layout()
plt.savefig('Visualizations/price_range_distribution.png')
plt.show()
# LEVEL 1 - TASK 4: ONLINE DELIVERY ANALYSIS

print("\n========== ONLINE DELIVERY ANALYSIS ==========")

# Count restaurants offering online delivery
delivery_counts = df['Has Online delivery'].value_counts()

print("\nOnline Delivery Availability:")
print(delivery_counts)

# Calculate percentage
delivery_percentage = (delivery_counts / len(df)) * 100

print("\nOnline Delivery Percentage:")
print(delivery_percentage.round(2))

# Compare average ratings
delivery_ratings = df.groupby(
    'Has Online delivery'
)['Aggregate rating'].mean()

print("\nAverage Rating by Online Delivery:")
print(delivery_ratings)

# Visualization
plt.figure(figsize=(8, 5))

sns.countplot(data=df, x='Has Online delivery')

plt.title('Online Delivery Availability')
plt.xlabel('Online Delivery')
plt.ylabel('Number of Restaurants')

plt.tight_layout()
plt.savefig('Visualizations/online_delivery.png')
plt.show()
# LEVEL 2 - TASK 1: RESTAURANT RATINGS

print("\n========== RESTAURANT RATINGS ANALYSIS ==========")

# Rating distribution
rating_distribution = df['Aggregate rating'].value_counts().sort_index()

print("\nRating Distribution:")
print(rating_distribution)

# Average rating
average_rating = df['Aggregate rating'].mean()

print("\nOverall Average Rating:", round(average_rating, 2))

# Average votes
average_votes = df['Votes'].mean()

print("Average Votes per Restaurant:", round(average_votes, 2))

# Most common rating
common_rating = df['Aggregate rating'].mode()[0]

print("Most Common Rating:", common_rating)

# Visualization
plt.figure(figsize=(10, 5))

sns.histplot(df['Aggregate rating'], bins=10, kde=True)

plt.title('Distribution of Restaurant Ratings')
plt.xlabel('Aggregate Rating')
plt.ylabel('Number of Restaurants')

plt.tight_layout()
plt.savefig('Visualizations/restaurant_ratings.png')
plt.show()
# LEVEL 2 - TASK 2: CUISINE COMBINATION

print("\n========== CUISINE COMBINATION ANALYSIS ==========")

# Count cuisine combinations
cuisine_combinations = df['Cuisines'].value_counts().head(10)

print("\nTop 10 Cuisine Combinations:")
print(cuisine_combinations)

# Average rating by cuisine combination
cuisine_ratings = df.groupby('Cuisines')['Aggregate rating'].mean()

print("\nTop 10 Cuisine Combinations by Average Rating:")
print(cuisine_ratings.sort_values(ascending=False).head(10))

# Visualization
plt.figure(figsize=(12, 6))

sns.barplot(
    x=cuisine_combinations.values,
    y=cuisine_combinations.index
)

plt.title('Top 10 Cuisine Combinations')
plt.xlabel('Number of Restaurants')
plt.ylabel('Cuisine Combinations')

plt.tight_layout()
plt.savefig('Visualizations/cuisine_combinations.png')
plt.show()
# LEVEL 2 - TASK 3: GEOGRAPHIC ANALYSIS

print("\n========== GEOGRAPHIC ANALYSIS ==========")

print("\nLatitude and Longitude Summary:")
print(df[['Latitude', 'Longitude']].describe())

plt.figure(figsize=(12, 7))

sns.scatterplot(
    data=df,
    x='Longitude',
    y='Latitude',
    hue='Aggregate rating',
    palette='viridis',
    alpha=0.6
)

plt.title('Geographic Distribution of Restaurants')
plt.xlabel('Longitude')
plt.ylabel('Latitude')
plt.tight_layout()

plt.savefig('Visualizations/geographic_analysis.png')
plt.show()
# LEVEL 2 - TASK 4: RESTAURANT CHAINS

print("\n========== RESTAURANT CHAINS ANALYSIS ==========")

# Count restaurants by name
restaurant_counts = df['Restaurant Name'].value_counts()

# Identify repeated restaurant names
chains = restaurant_counts[restaurant_counts > 1]

print("\nTop 10 Restaurant Chains:")
print(chains.head(10))

# Average rating of top chains
chain_ratings = df.groupby('Restaurant Name').agg(
    Outlet_Count=('Restaurant ID', 'count'),
    Average_Rating=('Aggregate rating', 'mean'),
    Total_Votes=('Votes', 'sum')
)

chain_ratings = chain_ratings[chain_ratings['Outlet_Count'] > 1]

print("\nTop 10 Chains by Outlet Count:")
print(chain_ratings.sort_values(
    by='Outlet_Count', ascending=False
).head(10))

# Visualization
plt.figure(figsize=(12, 6))

top_chains = chains.head(10)

sns.barplot(
    x=top_chains.values,
    y=top_chains.index
)

plt.title('Top 10 Restaurant Chains')
plt.xlabel('Number of Outlets')
plt.ylabel('Restaurant Name')

plt.tight_layout()
plt.savefig('Visualizations/restaurant_chains.png')
plt.show()