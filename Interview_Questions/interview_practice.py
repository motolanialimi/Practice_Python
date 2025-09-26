"""
Section 1: Data Cleaning and Preprocessing
Question:
You are given a dataset data.csv with the following issues:

Missing values in the age column.
Outliers in the income column, where values greater than $150,000 are considered outliers.

Write Python code to:

Fill missing values in the age column with the column's mean.
Remove rows with outliers in the income column.
"""

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Load the dataset
df = pd.read_csv('data.csv')

# Fill missing values in the 'age' column with the mean
df['age'] = df['age'].fillna(df['age'].mean())

# Remove outliers in the 'income' column
df = df[df['income'] <= 150000]

# Display the cleaned dataset
print(df.head())

"""
Section 2: Exploratory Data Analysis

Question:
You have a dataset sales_data.csv with the following columns: region, sales, and profit.

Write Python code to:

Calculate the total sales and average profit for each region.
Display the region with the highest average profit.
"""
# Load the dataset
df = pd.read_csv('sales_data.csv')

# Calculate total sales and average profit for each region
summary = df.groupby('region').agg(total_sales=('sales', 'sum'), avg_profit=('profit', 'mean'))

# Find the region with the highest average profit
highest_avg_profit_region = summary['avg_profit'].idxmax()

print(summary)
print(f"Region with highest average profit: {highest_avg_profit_region}")


"""
Section 3: Feature Engineering

Question:
Given a dataframe df with columns transaction_date (YYYY-MM-DD format) and sales_amount:

Create a new column year that extracts the year from transaction_date.
Add another column sales_category that labels sales as:
"High" if sales_amount is above 1000.
"Low" otherwise.

"""

# Create the 'year' column
df['year'] = pd.to_datetime(df['transaction_date']).dt.year

# Create the 'sales_category' column
df['sales_category'] = df['sales_amount'].apply(lambda x: 'High' if x > 1000 else 'Low')

print(df.head())


"""
Section 4: Machine Learning Model Implementation

Question:
You are building a classification model to predict whether a customer will buy a product (target column: 1 for buy, 0 for not buy). The dataset is provided as customer_data.csv.

Write Python code to:

Split the dataset into training (80%) and testing (20%) sets.
Train a logistic regression model using scikit-learn.
Calculate and print the model’s accuracy on the test set.
"""

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
import pandas as pd

# Load the dataset
df = pd.read_csv('customer_data.csv')

# Split the dataset into features and target
X = df.drop(columns=['target'])
y = df['target']

# Split into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train the logistic regression model
model = LogisticRegression()
model.fit(X_train, y_train)

# Predict on the test set
y_pred = model.predict(X_test)

# Calculate and print accuracy
accuracy = accuracy_score(y_test, y_pred)
print(f"Model Accuracy: {accuracy:.2f}")

"""Section 5: Data Storytelling and Insights
Question:
Imagine you are working with a dataset health_data.csv containing columns: age, bmi, and health_score.

Write Python code to:

Calculate the correlation between bmi and health_score.
Plot a scatterplot of bmi vs. health_score and add a regression line to visualize the trend.
Interpret the result of the correlation analysis.
"""

# Load the dataset
df = pd.read_csv('health_data.csv')

# Calculate the correlation
correlation = df['bmi'].corr(df['health_score'])
print(f"Correlation between BMI and Health Score: {correlation:.2f}")

# Plot the scatterplot with regression line
sns.regplot(x='bmi', y='health_score', data=df, ci=None)
plt.title('Scatterplot of BMI vs Health Score')
plt.xlabel('BMI')
plt.ylabel('Health Score')
plt.show()

# Interpretation
if correlation > 0:
    print("There is a positive correlation: Higher BMI is associated with higher health score.")
elif correlation < 0:
    print("There is a negative correlation: Higher BMI is associated with lower health score.")
else:
    print("No correlation between BMI and Health Score.")


