import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
# Load the dataset
df = pd.read_json('/content/sample_data/anscombe.json')
# Display basic information about the dataset
print(df.info())
# Display the first few rows of the dataset
print(df.head())
# Descriptive statistics
print(df.describe())
# Check for missing values
print(df.isnull().sum())
# Visualize the distribution of numerical variables
sns.pairplot(df, hue='Series') # Added hue to differentiate the series
plt.show()
# Visualize the distribution of categorical variables (using 'Series' as an example)
sns.countplot(x='Series', data=df) # Changed 'label' to 'Series'
plt.show()
# Correlation matrix for numerical variables
correlation_matrix = df.corr(numeric_only=True) # Added numeric_only=True for older pandas versions
sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm')
plt.show()
