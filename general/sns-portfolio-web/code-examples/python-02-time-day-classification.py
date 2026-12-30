import pandas as pd

import holidays

def label_vote_time(hour):
    if pd.isna(hour):
        return pd.NA
    hour = int(hour)
    if hour >= 20 or hour < 1:
        return '20시~1시'
    elif hour < 7:
        return '1시~7시'
    elif hour < 15:
        return '7시~15시'
    elif hour < 20:
        return '15시~20시'
    return pd.NA
question_df['vote_time_band'] = pd.to_numeric(question_df['vote_hour'], errors='coerce').map(label_vote_time)
vote_dates = pd.to_datetime(question_df['vote_date'], errors='coerce')
years = vote_dates.dropna().dt.year.unique()
kr_holidays = holidays.KR(years=years)
is_weekend = vote_dates.dt.dayofweek >= 5
is_public_holiday = vote_dates.map(lambda date: date.date() in kr_holidays if pd.notna(date) else False)
question_df['day_type'] = (is_weekend | is_public_holiday).map({True: '휴일', False: '평일'}).astype('string')
question_df.loc[vote_dates.isna(), 'day_type'] = pd.NA
question_df[['vote_date', 'vote_hour', 'vote_time_band', 'day_type']].head()
