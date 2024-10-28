import pandas as pd

import numpy as np
from matplotlib import pyplot as plt
import seaborn as sns
import csv

def collect_total_num(file_name):
    # Replace 'your_file.csv' with the path to your actual CSV file
    file_path = file_name

    # Load the CSV file into a DataFrame
    df = pd.read_csv(file_path)
    df = df.reset_index()
    # Display the first few rows of the DataFrame
    # print(df.head())

    invocation_num_list = []

    for index, row in df.iterrows():
        # print('row 1', row[2])
        ## row index is 1-1440
        num = row_num(row)

        # print('row interval',interval )
        invocation_num_list.append(num)

    print("min=",min(invocation_num_list))
    print("max=",max(invocation_num_list))



## calculate the number of invocations
def row_num(row):
    # print(row)

    # 2...1441
    num_invo = 0

    ##iterate over every row
    for i in range(2,1442):
        num_invo = num_invo + row[i] 
    
    return num_invo



if __name__ == "__main__":
    # plot_all()
    collect_total_num('1.csv')