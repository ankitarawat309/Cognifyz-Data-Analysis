# Cognifyz Data Analysis Project

## Project Overview
This project focuses on Exploratory Data Analysis (EDA) of a restaurant dataset containing information about restaurant locations, cuisines, ratings, pricing and online delivery services.

The objective was to clean, analyse and visualize restaurant data to identify useful business insights and understand customer preferences and restaurant performance.

## Dataset Information
- Total Records: 9,551
- Total Columns: 21
- Missing Values: 9 (in the Cuisines column)
- Duplicate Records: 0

The missing cuisine values were handled during data cleaning.

## Tools & Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Jupyter/VS Code

## Project Tasks

### Level 1: Basic Analysis
1. Top Cuisines – Identified the most popular cuisines.
2. City Analysis – Analysed restaurant distribution and average ratings across cities.
3. Price Range Distribution – Examined the distribution of restaurants across price categories.
4. Online Delivery – Analysed online delivery availability and its relationship with restaurant ratings.

### Level 2: Advanced Analysis
1. Restaurant Ratings – Examined rating distribution and calculated average ratings and votes.
2. Cuisine Combinations – Identified the most common cuisine combinations and analysed their ratings.
3. Geographic Analysis – Explored restaurant locations using longitude and latitude.
4. Restaurant Chains – Identified frequently occurring restaurant names and analysed their performance.

## Key Findings

- North Indian cuisine was the most common cuisine, appearing in 3,960 restaurants.
- Chinese cuisine appeared in 2,735 restaurants.
- Fast Food appeared in 1,986 restaurants.
- Approximately 25.66% of restaurants offered online delivery.
- Restaurants offering online delivery had a higher average rating (3.25) than restaurants without online delivery (2.47).

## Visualizations
The project includes eight visualizations covering:
- Top 3 Cuisines
- Top 10 Cities
- Price Range Distribution
- Online Delivery Analysis
- Restaurant Ratings
- Cuisine Combinations
- Geographic Analysis
- Restaurant Chains

All visualization images are available in the `Visualizations` folder.

## Project Structure

- `Dataset/` – Original and cleaned datasets
- `Python Files/` – Python analysis script
- `Visualizations/` – Generated charts and graphs
- `Reports/` – Project analysis report
- `README.md` – Project documentation

## How to Run the Project

1. Clone or download this repository.
2. Install the required Python libraries:

   `pip install pandas numpy matplotlib seaborn`

3. Open the project folder in VS Code.
4. Run the Python analysis script:

   `python "Python Files/cognifyz_analysis.py"`

## Conclusion
This project helped develop practical skills in data cleaning, exploratory data analysis, statistical understanding and data visualization using Python.

It also provided an opportunity to convert raw restaurant data into meaningful insights that can support business understanding and decision-making.

---

**Project Category:** Data Analysis

**Technologies:** Python | Pandas | NumPy | Matplotlib | Seaborn
