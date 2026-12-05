# -*- coding: utf-8 -*-
"""
Spyder Editor

This is a temporary script file.
"""
import pandas as pd
import numpy as np
import glob

folder = r'C:\data'

files = sorted(glob.glob(folder + '/**/*.csv', recursive=True))

print('Number of CSV files:', len(files))

columns = ['ride_id', 'rideable_type', 'started_at', 'ended_at', 'start_station_name', 'start_station_id', 'end_station_name', 'end_station_id','member_casual']


rng = np.random.default_rng(42)

samples = []
total_rows = 0

for file in files:
    for chunk in pd.read_csv(file, usecols=columns, chunksize=100000, dtype={'start_station_id': str, 'end_station_id': str}):
        total_rows += len(chunk)
        samples.append(chunk.sample(frac=0.01, random_state=rng))

df = pd.concat(samples, ignore_index=True)

sampled_rows = len(df)

print('Original trips:', total_rows)
print('Sampled trips:', sampled_rows)

print(df.isna().sum())
print('Duplicate ride IDs:', df['ride_id'].duplicated().sum())

for column in ['started_at', 'ended_at']:
    df[column] = pd.to_datetime(df[column], format='mixed', errors='coerce')

df = df.dropna(subset=['ride_id', 'started_at', 'ended_at'])
df = df.drop_duplicates(subset='ride_id').copy()

df['duration'] = (df['ended_at'] - df['started_at']).dt.total_seconds() / 60

df = df[(df['duration'] > 0) &(df['duration'] <= 1440)].copy()

df['date'] = df['started_at'].dt.normalize()
df['hour'] = df['started_at'].dt.hour
df['weekday'] = df['started_at'].dt.day_name()
df['weekday_num'] = df['started_at'].dt.dayofweek
df['month'] = df['started_at'].dt.month
df['year'] = df['started_at'].dt.year
df['weekend'] = (df['weekday_num'] >= 5).astype(int)

print('Cleaned trips:', len(df))
print('Removed trips:', sampled_rows - len(df))

print('Earliest date:', df['date'].min())
print('Latest date:', df['date'].max())

print(df.groupby(['year', 'month']).size())

df.info()

df.to_csv('C:/data/citibike_cleaned.csv', index=False)

