import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress
import numpy as np


def draw_plot():
    # Read data
    df = pd.read_csv('epa-sea-level.csv')

    # Scatter plot
    plt.scatter(df['Year'], df['CSIRO Adjusted Sea Level'])

    # First best fit line (1880–latest)
    res = linregress(df['Year'], df['CSIRO Adjusted Sea Level'])
    x_pred = np.arange(df['Year'].min(), 2051)
    y_pred = res.slope * x_pred + res.intercept
    plt.plot(x_pred, y_pred, 'r')

    # Second best fit line (2000–latest)
    df_recent = df[df['Year'] >= 2000]
    res_recent = linregress(df_recent['Year'], df_recent['CSIRO Adjusted Sea Level'])
    x_recent_pred = np.arange(2000, 2051)
    y_recent_pred = res_recent.slope * x_recent_pred + res_recent.intercept
    plt.plot(x_recent_pred, y_recent_pred, 'g')

    # Labels
    plt.xlabel('Year')
    plt.ylabel('Sea Level (inches)')
    plt.title('Rise in Sea Level')

    plt.savefig('sea_level_plot.png')
    return plt.gca()