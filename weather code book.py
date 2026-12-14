# -*- coding: utf-8 -*-
"""
Created on Wed Dec  2 21:40:18 2026

@author: grlee
"""
import pandas as pd
import os

# data lives one folder above this repo (same place the notebook reads from)
folder = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')


#simple accessing of the dataframe
url = ('https://www.ncei.noaa.gov/access/services/data/v1'
    '?dataset=daily-summaries'
    '&stations=USW00094728'
    '&startDate=2026-04-01'
    '&endDate=2026-06-30'
    '&dataTypes=TMAX,TMIN,PRCP,SNOW'
    '&units=standard'
    '&format=csv'
)

weather = pd.read_csv(url)

#standard preprocessing checks
print(weather.head())
print(weather.shape)
print(weather.columns)
weather.info()
print(weather.isna().sum())

#dropped the column since all data is taken from the same station
weather = weather.drop(columns=['STATION'])

#renamed columns for easier future reference
weather = weather.rename(columns={'DATE': 'date', 'PRCP': 'precipitation', 'SNOW': 'snowfall', 'TMAX': 'max_temp', 'TMIN': 'min_temp'})

#converting date data type for ease of future use
weather['date'] = pd.to_datetime(weather['date'])

#created new column for future use
weather['avg_temp'] = (weather['max_temp'] + weather['min_temp']) / 2


#more preprocessing checks
print('Duplicate dates:', weather['date'].duplicated().sum())

print(weather.head())

print(weather.describe())

print(weather.nunique())

#opened the citibike dataframe to start merging
df = pd.read_csv(folder + '/citibike_cleaned.csv')


#ensuring that the date data types are all standard for merging
df['date'] = pd.to_datetime(df['date'])
df['started_at'] = pd.to_datetime(df['started_at'], format='mixed')

#merging the two dataframes using the same date column
df = pd.merge(df, weather, on='date', how='left', validate='many_to_one')

#checking to see if there are the same number of rows that we started with
print(df.isna().sum())

#reorganize the merged dataframe to go from earliest to latest date while also resetting the index (and dropping the new index column that would've been created)
df = df.sort_values('started_at').reset_index(drop=True)

#exported the newly created dataframe to a csv so that team can use for future reference
df.to_csv(folder + '/citibike_cleaned_weather.csv', index=False)
