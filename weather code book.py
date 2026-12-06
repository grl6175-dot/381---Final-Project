# -*- coding: utf-8 -*-
"""
Created on Wed Dec  2 21:40:18 2026

@author: grlee
"""
import pandas as pd
import os

# data lives one folder above this repo (same place the notebook reads from)
folder = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')

url = ('https://www.ncei.noaa.gov/access/services/data/v1'
    '?dataset=daily-summaries'
    '&stations=USW00094728'
    '&startDate=2025-04-01'
    '&endDate=2025-06-30'
    '&dataTypes=TMAX,TMIN,PRCP,SNOW'
    '&units=standard'
    '&format=csv'
)

weather = pd.read_csv(url)

print(weather.head())
print(weather.shape)
print(weather.columns)
weather.info()
print(weather.isna().sum())

weather = weather.drop(columns=['STATION'])

weather = weather.rename(columns={'DATE': 'date', 'PRCP': 'precipitation', 'SNOW': 'snowfall', 'TMAX': 'max_temp', 'TMIN': 'min_temp'})

weather['date'] = pd.to_datetime(weather['date'])

weather['avg_temp'] = (weather['max_temp'] + weather['min_temp']) / 2

print('Duplicate dates:', weather['date'].duplicated().sum())

print(weather.head())

print(weather.describe())

print(weather.nunique())

df = pd.read_csv(folder + '/citibike_cleaned.csv')

df['date'] = pd.to_datetime(df['date'])
df['started_at'] = pd.to_datetime(df['started_at'], format='mixed')

df = pd.merge(df, weather, on='date', how='left', validate='many_to_one')

print(df.isna().sum())

df = df.sort_values('started_at').reset_index(drop=True)

df.to_csv(folder + '/citibike_cleaned_weather.csv', index=False)