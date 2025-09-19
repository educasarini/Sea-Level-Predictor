import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress

def draw_plot():
    # Read data from file
    df = pd.read_csv('epa-sea-level.csv')

    # Create scatter plot
    plt.figure(figsize=(10, 6))
    plt.scatter(df['Year'], df['CSIRO Adjusted Sea Level'])

    # Create first line of best fit (using all data)
    result_all = linregress(df['Year'], df['CSIRO Adjusted Sea Level'])
    # Generate years range up to 2050
    years_extended = list(range(df['Year'].min(), 2051))
    # y = slope * x + intercept for all years
    y_pred_all = [result_all.slope * year + result_all.intercept for year in years_extended]
    plt.plot(years_extended, y_pred_all)

    # Create second line of best fit (from year 2000 onwards)
    df_recent = df[df['Year'] >= 2000]
    result_recent = linregress(df_recent['Year'], df_recent['CSIRO Adjusted Sea Level'])
    years_recent = list(range(2000, 2051))
    y_pred_recent = [result_recent.slope * year + result_recent.intercept for year in years_recent]
    plt.plot(years_recent, y_pred_recent)

    # Add labels and title
    plt.xlabel('Year')
    plt.ylabel('Sea Level (inches)')
    plt.title('Rise in Sea Level')
    plt.xticks([1850, 1875, 1900, 1925, 1950, 1975, 2000, 2025, 2050, 2075])
    
    # Save plot and return data for testing (DO NOT MODIFY)
    plt.savefig('sea_level_plot.png')
    return plt.gca()