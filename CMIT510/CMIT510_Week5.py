############################
# Ryan P. Gingery
# Dr. Kimberly Ford
# 03 August 2025
#
# Course: Week 5 Assignment 2 - CMIT-510
#
# Assignment Aim: In this assignment, you will create a script
# to clean a data file. Using that file, you will perform several
# data cleaning tasks as outlined below. Once the data cleaning
# is completed, you will save the file using the format
# lastname_assignment5.csv.
#
############################

import pandas as pd

#======================================
# Helper Function
#======================================
# set title blank, separator characters set to =, and set length to 88
def print_section_separators(title=None, char="=", length=88):
    # print separator lines
    print(char * length)
    # if a title is used when the function is called print the title and
    # a separator line under it otherwise only print single separator line
    if title:
        print(f"** {title} **")
        print(char * length)

#======================================
# Assignment Functions
#======================================
def initializeData(file):
    print_section_separators("initializeData Function")
    try:
        # store in data frame
        df = pd.read_csv(file)
        # Printing the top 20 rows of data.
        print(f"The top 20 Rows:\n {df.head(20)}")
        print_section_separators()
        # Printing the column names.
        print(f"Column Names:\n {df.columns.tolist()}")
        # Rename the 7th column, column G in the CSV file, to stock_symbol.
        df = df.rename(columns={'Unnamed: 6' : 'stock_symbol'})
        print(f"Column Names:\n {df.columns.tolist()}")
        # Drop the 8th column, column H in the CSV file as it is not needed.
        df = df.drop(['Unnamed: 7'], axis=1)
        print_section_separators()
        # Printing the top 20 rows of data to view the change.
        print(f"The top 20 Rows:\n {df.head(20)}")
        print_section_separators()
        # Printing the number of rows and columns.
        print(f"Number of Rows and Columns (Shape):\n {df.shape}")
        # Printing a count of the columns.
        print(f"Count of Columns:\n {df.count()}")

        # Return the data frame.
        return df

    # Add the exception and store the error caught in a variable to be printed
    # back out to the user to see what went wrong
    except Exception as excep:
        print("Error with file:", excep)

def doDataCleaningA(df1):
    print_section_separators("doDataCleaningA Function")
    df1.dropna(inplace = True)
    # Printing the top 20 rows of data to view the change.
    print(f"The top 20 Rows:\n {df1.head(20)}")
    # Printing the number of rows and columns.
    print(f"Number of Rows and Columns (Shape):\n {df1.shape}")
    # Printing a count of the columns.
    print(f"Count of Columns:\n {df1.count()}")

    return df1

def doDataCleaningB(df2):
    print_section_separators("doDataCleaningB Function")
    # Check for duplicate ID values & print them
    print("Check for duplicated IDs:\n", df2.id.duplicated().sum())
    # Print the number of duplicated id, stock_market, and stock_symbol values.
    print("How many duplicated rows:\n", df2.duplicated(subset=['id', 'stock_market', 'stock_symbol']).sum())
    # Print the duplicate ID values.
    duplicateIds = df2[df2.duplicated(subset=['id'], keep = False)]
    print("Duplicate ID values:\n", duplicateIds)
    # Print any duplicate rows for the whole data frame.
    duplicateRows = df2[df2.duplicated(keep = False)]
    print("Duplicated rows in the entire data frame:\n", duplicateRows)
    # Drop any duplicates and keep the first duplicate row.
    df2.drop_duplicates(keep='first', inplace = True)
    # Print any duplicate rows for the whole data frame after the initial drop.
    duplicateRowsAfter = df2[df2.duplicated(keep=False)]
    print("Duplicated rows in the entire data frame after dropping:\n", duplicateRowsAfter)
    # Printing the number of rows and columns.
    print(f"Number of Rows and Columns (Shape):\n {df2.shape}")
    # Printing a count of the columns.
    print(f"Count of Columns:\n {df2.count()}")

    return df2

def fixID(df4):
    print_section_separators("fixID Function")
    # Renumber the ID column.
    # Ensure first ID row starts with 0.
    df4['id'] = range(len(df4))
    # Printing the number of rows and columns.
    print(f"Number of Rows and Columns (Shape):\n {df4.shape}")
    # Printing a count of the columns.
    print(f"Count of Columns:\n {df4.count()}")

    # Return the fixed data frame.
    return df4

def main():
    # initialize & get clean df
    df1 = initializeData('cmit510_week5_assignment.csv')
    if df1 is not None:
        # Pass in the latest data frame after the initialization above.
        # Pass the returned data frame to the doDataCleaningA function.
        df2 = doDataCleaningA(df1)
        # Pass the returned data frame to the doDataCleaningB function.
        df4 = doDataCleaningB(df2)
        # Call the fixID data frame using the data frame returned from the doDataCleaningB function.
        dfFinalClean = fixID(df4)

        # Perform a check for any missing ID values.
        # Check the results and print if there are any missing ID values.
        print("Data count:\n", dfFinalClean.count())
        # Drop any remaining missing values.
        dfFinalClean.dropna(inplace = True)
        # Save the clean df to CSV
        dfFinalClean.to_csv('Gingery_assignment5.csv', index=False)

# run the program
main()