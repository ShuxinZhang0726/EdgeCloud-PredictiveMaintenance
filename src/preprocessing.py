def prepare(df):
    return df[['time','temperature','vibration']].values, df['health'].values
