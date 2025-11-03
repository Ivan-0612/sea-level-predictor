import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress

def draw_plot():
    # Read data from file
    df = pd.read_csv("epa-sea-level.csv")

    # Create scatter plot
    fig,ax = plt.subplots()
    ax.scatter(df['Year'],df['CSIRO Adjusted Sea Level'], s=10)
    
    # Create first line of best fit
    slope = linregress(df['Year'],df['CSIRO Adjusted Sea Level']).slope
    intercept = linregress(df['Year'],df['CSIRO Adjusted Sea Level']).intercept
    regression_line = slope * df['Year'] + intercept
    ax.plot(df['Year'],regression_line, color='red')

    # Create second line of best fit
    df_2000 = df[df['Year']>= 2000]
    years = df_2000['Year']
    years = pd.concat([years,pd.Series([2050])], ignore_index=True)
    
    slope_2 = linregress(df_2000['Year'],df_2000['CSIRO Adjusted Sea Level']).slope
    intercept_2 = linregress(df_2000['Year'],df_2000['CSIRO Adjusted Sea Level']).intercept
    regression_line_2 = slope_2 * years + intercept_2
    ax.plot(years,regression_line_2, color='green')
    
    # Add labels and title
    ax.set_xlabel('Year')
    ax.set_ylabel('Sea Level (inches)')
    ax.set_title('Rise in Sea Level')
    
    # Save plot and return data for testing (DO NOT MODIFY)
    plt.savefig('sea_level_plot.png')
    return plt.gca()