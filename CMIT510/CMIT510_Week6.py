############################
# Ryan P. Gingery
# Dr. Kimberly Ford
# 10 August 2025
#
# Course: Week 6 Assignment - CMIT-510
#
# Assignment Aim:
#
############################

import pandas as pd

'''
Function: readCSV

Purpose: To take in a file and perform exploratory analysis

Return: Dataframe
'''

def readData(file):

    try:
        df = pd.read_csv(file)

        print("Print the first 5 rows\n", df.head(5))

        print('Print the column headers\n', df.columns)

        print('Print the column shape\n', df.shape)

        return df

    except Exception as e:
        print("Issue opening CSV file", e)


df1 = readData('cmit510_week6_lecture1.csv')

df2 = readData('cmit510_week6_lecture2.csv')

df2.rename(columns={"id": "icd10_id", "diag_code": "code", "proc_num": "proc_code"}, inplace=True)

print('Print the column headers after remaining', df2.columns)

df2 = df2[['icd10_id', 'code', 'dx_desc_long', 'dx_desc_short', 'proc_code', 'proc_desc_long', 'proc_desc_short']]

print('Print the column headers for df2 after ordering', df2.columns)

concatDF = pd.concat([df1,df2])

print('Print the merged column headers', concatDF.columns)

print('Print the column shape', concatDF.shape)