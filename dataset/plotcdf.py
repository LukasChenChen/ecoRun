import pandas as pd

import numpy as np
from matplotlib import pyplot as plt
import seaborn as sns
import csv

def plot(file_name):
    df = pd.read_excel(file_name)

    avg_interval_list = []
    for i in range(1,15):
        day = list(df['Day '+str(i)])
    
        sns.kdeplot(data = day, cumulative = True, label = "Day" + str(i) ,palette="crest",alpha=.5)
     
    plt.legend()
    plt.ylabel('CDF', fontsize=16)
    plt.xlabel('Avg. inter-arrival time of invocations (minutes)', fontsize=16)
    plt.grid()
    plt.xticks(fontsize=14)
    plt.yticks(fontsize=14)
    

    ax = plt.gca()
    ax.set_xlim([0, 1800])
    # ax.set_ylim([0, 1.2])
    # ticks = [0,30,200,400,600,800,1000,1200,1400,1600,1800]  # use particular ticks
    # plt.xticks(ticks)
    # plt.axvspan(0, 10, color='grey', alpha=0.5)  ## highlight region
    # plt.axvspan(0, 30,  ymax=0.3, color=(227/255,26/255,28/255))
    plt.show()
    print('finish plot all ')


def find_nearest(array, value):
    array = np.asarray(array)
    idx = (np.abs(array - value)).argmin()
    return array[idx]

if __name__ == "__main__":
    # plot_all()
    plot('result.xlsx')