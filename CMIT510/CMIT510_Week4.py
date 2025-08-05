############################
# Ryan P. Gingery
# Dr. Kimberly Ford
# 27 July 2025
#
# Course: Week 4 Assignment 1 - CMIT-510
#
# Assignment Aim: In this assignment, you will explore three
# different types of file formats: Comma Separated Value (CSV),
# JavaScript Object Notation (JSON), and Extensible Markup Language (XML).
# The pandas library is used to create dataframes and can be useful
# for this assignment.
#
############################

import pandas as pd
import matplotlib.pyplot as plt
import math
import xlrd
import pyarrow
import csv

#function for the CSV file to explore job titles
def doCSV(file):
    print("=============================================================================")
    print("CSV FILE")
    # exception handling in the event file does not read correctly
    try:
        # store in data frame
        df = pd.read_csv(file)
        # Printing the top 10 rows of data.
        print(f"The top 10 Rows:\n {df.head(10)}")
        print("=============================================================================")
        # Printing the column names.
        print(f"Column Names:\n {df.columns.tolist()}")
        print("=============================================================================")
        # Printing the data types.
        print(f"Data Types:\n {df.dtypes}")
        print("=============================================================================")
        # Printing the number of rows and columns.
        print(f"Number of Rows and Columns (Shape):\n {df.shape}")
        print("=============================================================================")
        # Printing a count of the columns.
        print(f"Count of Columns:\n {df.count()}")
        print("=============================================================================")

        # Creating the Bar Chart
        topJobTitles = df['job_title'].value_counts().head(10)
        topJobTitles.plot(kind='bar')
        # Add a title to the chart
        plt.title("Count of Top Job Titles - Ryan G.")
        # Add X label
        plt.xlabel("Job Title")
        # Add Y label
        plt.ylabel("Counts")
        # tight layout to ensure everything fits
        plt.tight_layout()
        plt.show()

        # Return the most occurring job title.
        return topJobTitles.idxmax()

    # Add the exception and store the error caught in a variable to be printed
    # back out to the user to see what went wrong
    except Exception as excep:
        print("Error with file:", excep)

# Function for the JSON file to explore languages
def doJSON(file):

    print("=============================================================================")
    print("JSON FILE")
    # exception handling in the event file does not read correctly
    try:
        # store in data frame
        df = pd.read_json(file)
        # Printing the top 10 rows of data.
        print(f"The top 10 Rows:\n {df.head(10)}")
        print("=============================================================================")
        # Printing the column names.
        print(f"Column Names:\n {df.columns.tolist()}")
        print("=============================================================================")
        # Printing the data types.
        print(f"Data Types:\n {df.dtypes}")
        print("=============================================================================")
        # Printing the number of rows and columns.
        print(f"Number of Rows and Columns (Shape):\n {df.shape}")
        print("=============================================================================")
        # Printing a count of the columns.
        print(f"Count of Columns:\n {df.count()}")
        print("=============================================================================")

        # Creating the Bar Chart
        topLanguages = df['language'].value_counts().head(10)
        topLanguages.plot(kind='bar')
        # Add a title to the chart
        plt.title("Count of Top Languages - Ryan G.")
        # Add X label
        plt.xlabel("Language")
        # Add Y label
        plt.ylabel("Counts")
        # tight layout to ensure everything fits
        plt.tight_layout()
        plt.show()

        # return the most occurring language.
        return topLanguages.idxmax()

    # Add the exception and store the error caught in a variable to be printed
    # back out to the user to see what went wrong
    except Exception as excep:
        print("Error with file:", excep)

def doXML(file):

    print("=============================================================================")
    print("XML FILE")
    # exception handling in the event file does not read correctly
    try:
        # store in data frame
        df = pd.read_xml(file, parser="etree")
        # Printing the top 10 rows of data.
        print(f"The top 10 Rows:\n {df.head(10)}")
        print("=============================================================================")
        # Printing the column names.
        print(f"Column Names:\n {df.columns.tolist()}")
        print("=============================================================================")
        # Printing the data types.
        print(f"Data Types:\n {df.dtypes}")
        print("=============================================================================")
        # Printing the number of rows and columns.
        print(f"Number of Rows and Columns (Shape):\n {df.shape}")
        print("=============================================================================")
        # Printing a count of the columns.
        print(f"Count of Columns:\n {df.count()}")
        print("=============================================================================")

        # Creating the Bar Chart
        topDomainName = df['domain_name'].value_counts().head(10)
        topDomainName.plot(kind='bar')
        # Add a title to the chart
        plt.title("Count of Top Domain Names - Ryan G.")
        # Add X label
        plt.xlabel("Domain Name")
        # Add Y label
        plt.ylabel("Counts")
        # tight layout to ensure everything fits
        plt.tight_layout()
        plt.show()

        # return the most occurring Domain Name.
        return topDomainName.idxmax()

    # Add the exception and store the error caught in a variable to be printed
    # back out to the user to see what went wrong
    except Exception as excep:
        print("Error with file:", excep)


def main():
    print("=============================================================================")
    # Call the doCSV function and print the most occurring job title
    mostOccurringJob = doCSV("week4subset.csv")
    print(f"Most Occurring Job Title:\n {mostOccurringJob}")
    print("=============================================================================")
    # Call the doJSON function and print the most occurring language
    mostOccurringLanguage = doJSON("week4subset.json")
    print(f"Most Occurring Language:\n {mostOccurringLanguage}")
    print("=============================================================================")
    # Call the doXML function and print the most occurring Domain Name
    mostOccurringDomain = doXML("week4subset.xml")
    print(f"Most Occurring Domain Name:\n {mostOccurringDomain}")
    print("=============================================================================")

main()
