import streamlit as st
import pandas as pd

df= pd.read_csv(r'C:\Users\USER\OneDrive\Desktop\EDA\Gold_Price\prices.csv')
df['date'] = pd.to_datetime(df['date'])

today_price = df.iloc[-1]['price_per_gram']
today_date = df.iloc[-1]['date']

st.title('💰 Gold Rate Tracker - India')

st.metric(label="Today's Gold Rate (₹ / gram)",
          value = f"₹ {today_price}",
          delta =None )

st.write(f"📅 Date: {today_date.date()}")