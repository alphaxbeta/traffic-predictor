import pandas as pd

df = pd.read_csv("../dataset/Metro_Interstate_Traffic_Volume.csv")

df['date_time'] = pd.to_datetime(df['date_time'])

df['hour'] = df['date_time'].dt.hour
df['day'] = df['date_time'].dt.dayofweek

df['traffic_level'] = pd.cut(
    df['traffic_volume'],
    bins=[0,2000,4000,10000],
    labels=[0,1,2]
)

df = df[['hour','day','temp','clouds_all','rain_1h','traffic_level']]

df.dropna(inplace=True)

df.to_csv("processed_data.csv",index=False)

print("Data preprocessing completed")