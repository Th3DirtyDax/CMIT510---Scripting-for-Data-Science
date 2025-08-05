############################
# Ryan P. Gingery
# Dr. Kimberly Ford
# 20 July 2025
#
# Course: Week 3 Assignment 1 - CMIT-510
#
# Assignment Aim: In this assignment, you will explore the numpy, pandas,
# matplotlib, and scikit learn libraries used for programming in Data Science.
# These libraries are the more common ones and provide the foundation for
# further data science programming in Python.
#
############################
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.model_selection import train_test_split
from sklearn import datasets, linear_model
import ipaddress

print("=========================================================================")
print("USING NUMPY")
# USING NUMPY
# Create a random integer numpy array that chooses 100 values that are from 1 to 50
# Add error handling
try:
    randomArray = np.random.randint(1, 51, size = 100)
    # Print the results
    print(randomArray)
# Add the exception and store the error caught in a variable to be printed
# back out to the user to see what went wrong
except Exception as excep:
    print("Error creating array:", excep)

print("=========================================================================")
# Print the sum, minimum and maximum values, the average
# and standard deviation using the numpy array values.
print("The Sum:",np.sum(randomArray))
print("The Min:", np.min(randomArray))
print("The Max:", np.max(randomArray))
print("The Average:", np.mean(randomArray))
print("Standard Deviation:", np.std(randomArray))
print("=========================================================================")

# Print the 3rd, 25th, and last value in the numpy array.
print("3rd Value:", randomArray[2])
print("25th Value:", randomArray[26])
print("Last Value:", randomArray[-1])
print("=========================================================================")

# Reshape the numpy array to a 10 by 10 matrix.
# Print the 10x10 matrix.
createMatrix = randomArray.reshape(10, 10)
print("10 x 10 Matrix:")
print(createMatrix)
print("=========================================================================")

print("USING PANDAS")
# USING PANDAS
# Using the numpy matrix, slice for row 2 only, convert to a
# pandas series and index using a, b, c, d, e, f, g, h, i, j.
sliceRow2 = createMatrix[1]
# Convert
newSeries = pd.Series(sliceRow2, index=list('abcdefghij'))
print("Row 2 Index:")
print(newSeries)
print("=========================================================================")
print("Index f:")
print(newSeries['f'])
print("=========================================================================")
print("Values Less Than 25:")
print(newSeries[newSeries < 25])
print("=========================================================================")
print("Counts:")
print(newSeries.value_counts())
print("=========================================================================")

# Create address Dictionary
addressDict = {'FirstName' : ['Jane','Frank','George','Emily','Pat'],
     'LastName' : ['Doe','Doe','Smith','Johnson','Jones'],
     'StreetAddress' : ['123 Home Street', '123 Home Street', 'ABC South Street', '1 Second Street', '2 North Street'],
     'City' : ['Olympia', 'Olympia', 'Seattle', 'San Francisco', 'Portland'],
     'State' : ['WA', 'WA', 'WA', 'CA', 'OR'],
     'Residents' : [50, 50, 50, np.nan, 20]}
# Convert dictionary to pandas dataframe
# Add error handling
try:
    df = pd.DataFrame(addressDict)
except Exception as excep:
    print("Error creating array:", excep)

#Print the column headers for the data frame.
print("Column Headers:")
print(df.columns)
print("=========================================================================")
# Print the first three rows of the data frame.
print("First three Rows:")
print(df.head(3))
print("=========================================================================")
# Print the number of rows and columns for the data frame.
print("Number of Rows and Columns:")
print(df.shape)
print("=========================================================================")
# Print the result of a data frame check for the last name Doe.
print("Last Name: Doe")
print(df[df["LastName"]=="Doe"])
print("=========================================================================")
# Print the state counts.
print("State Counts:")
print(df["State"].value_counts())
print("=========================================================================")
# Convert the missing residents value to 120 and save in the data frame.
df = df.fillna({"Residents": 120})
# Print the data frame with the change.
print(df)
print("=========================================================================")

print("USING MATPLOTLIB")
# USING MATPLOTLIB
# Plot a line chart for the state counts.
stateCounts = df["State"].value_counts()
stateCounts.plot(kind="line")
# Add a grid to the plot.
plt.grid(True)
# Plot the chart
plt.show()
print("=========================================================================")

# Plot a bar chart for the state counts.
# Use green, orange, and blue for the bar colors.
barColors = ['green', 'orange', 'blue']
stateCounts.plot(kind="bar", color=barColors)
# Add a title to the chart
plt.title("Count of People in Each State - Ryan G.")
# Add X label STATE
plt.xlabel("States")
# Add Y label NUMBER OF PEOPLE
plt.ylabel("Number of People")

# Plot the chart
plt.show()
print("=========================================================================")

# Create a pie chart for state counts.
stateCounts.plot(kind="pie")
# Add a title called Count of People in Each State.
plt.title("Count of People in Each State")

# Show the plot and include it in the assignment submission.
plt.show()
print("=========================================================================")

# Create a horizontal subplot that includes a bar and pie chart.
# 1 Row and 2 Columns
fig, axes = plt.subplots(1, 2, figsize=(12, 6))
#Set the colors
barColors = ['green', 'orange', 'blue']
#Create the bar chart
stateCounts.plot(kind="bar", color=barColors, ax=axes[0])
# Add X label STATE
axes[0].set_xlabel("States")
#Create the bar chart
stateCounts.plot(kind="pie", ax=axes[1])
# Add X label STATE
axes[1].set_xlabel("States")
# Plot the charts
plt.show()
print("=========================================================================")

print("USING SCIKIT-LEARN (SKLEARN)")
# USING SCIKIT-LEARN (SKLEARN)
# Sample Text of states previously used
stateTextList = ["Washington", "Washington", "Washington", "California", "Oregon"]
# Create a count vectorization object:
cv = CountVectorizer()
# Fit the CountVectorizer model to the data frame
cv.fit(stateTextList)
# Printing the identified Unique words along with their indices
print("Vocabulary: ", cv.vocabulary_)
print("=========================================================================")
# Encode the data frame
cvt = cv.transform(stateTextList)
# Print the encoded text
print("Data frame text encoded\n", cvt.toarray())
print("=========================================================================")
# Convert the states to number for analysis and call it myStates.
myStates = {"WA": 1, "CA":2, "OR":3}
# Update the data frame to use the numbers for the states.
df["State"] = df["State"].map(myStates)
# Print the first five rows of the data frame with changes.
print(df.head())
# Convert the state row as a numpy array and assign it to the y variable.
y = df["State"].to_numpy()
# Convert the residents as a numpy array and assign it to the X variable.
x = df["Residents"].to_numpy()
# Perform a train/test split using X and y variables.
x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.33, random_state=42)
print("=========================================================================")
# Print X_train, X_test, y_train, and y_test values to show how the data was split.
print("x_train:", x_train)
print("----------------------------")
print("x_test:", x_test)
print("----------------------------")
print("y_train:", y_train)
print("----------------------------")
print("y_test:", y_test)
print("----------------------------")

# create getStateKeyValue Function
# To print the numerical values for a state
def getStateKeyValue(addressDict):
  for item in addressDict:
     print("The key value pair:", item, "converted to", addressDict[item])

# Create a linear regression object:
linreg = linear_model.LinearRegression()
# Apply the model to the training data set:
linreg.fit(x_train.reshape(-1,1), y_train)
#Predict what the state would be if the residents value was 50.
predictStateNum = linreg.predict([[50]])
# Using the getStateKeyValue function, pass the myState dictionary.
getStateKeyValue(myStates)
# Print the predicted result for the state for 50.
print(f"50 residents state number prediction is: {int(predictStateNum[0])}")
