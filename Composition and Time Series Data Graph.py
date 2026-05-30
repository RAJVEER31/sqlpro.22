#Check if any null values are present in the dataset (handle if any)
#Check the details of the dataset (types of features etc.)
#Create a pie chart for feature Fuel Type
#Customize this pie chart by setting the wedge props
#Create a pie chart for feature Vehicle Class
#Display all the readings of CO2 emissions using a line plot. Set labels and title as well
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
# Load the dataset
data = pd.read_csv('FuelConsumption.csv')
# Check for null values
print(data.isnull().sum())
# Check the details of the dataset
print(data.info())
# Normalize column names (the CSV uses uppercase/no spaces)
data.columns = [str(c).strip().lower() for c in data.columns]

# Create a pie chart for feature Fuel Type (CSV column: fueltype)
fuel_type_col = 'fueltype'
if fuel_type_col not in data.columns:
    raise KeyError(f"Expected column '{fuel_type_col}' not found. Available columns: {list(data.columns)}")

fuel_type_counts = data[fuel_type_col].value_counts()
plt.figure(figsize=(8, 8))
plt.pie(
    fuel_type_counts,
    labels=fuel_type_counts.index,
    autopct='%1.1f%%',
    startangle=140,
    wedgeprops={'edgecolor': 'black'}
)
plt.title('Distribution of Fuel Types')
plt.axis('equal')  # Equal aspect ratio ensures that pie chart is circular
plt.show()

# Create a pie chart for feature Vehicle Class (CSV column: vehicleclass)
vehicle_class_col = 'vehicleclass'
if vehicle_class_col not in data.columns:
    raise KeyError(f"Expected column '{vehicle_class_col}' not found. Available columns: {list(data.columns)}")

vehicle_class_counts = data[vehicle_class_col].value_counts()
plt.figure(figsize=(8, 8))
plt.pie(
    vehicle_class_counts,
    labels=vehicle_class_counts.index,
    autopct='%1.1f%%',
    startangle=140,
    wedgeprops={'edgecolor': 'black'}
)
plt.title('Distribution of Vehicle Classes')
plt.axis('equal')  # Equal aspect ratio ensures that pie chart is circular
plt.show()

# Display all the readings of CO2 emissions using a line plot (CSV column: co2emissions)
co2_col = 'co2emissions'
if co2_col not in data.columns:
    raise KeyError(f"Expected column '{co2_col}' not found. Available columns: {list(data.columns)}")

plt.figure(figsize=(12, 6))
plt.plot(data[co2_col], marker='o', linestyle='-', color='b')
plt.title('CO2 Emissions Over Time')
plt.xlabel('Index')
plt.ylabel('CO2 Emissions (g/km)')
plt.grid()
plt.show()
