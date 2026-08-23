import pandas as pd
import numpy as np
from datetime import datetime, timedelta

start_date = datetime(2024, 1, 1)
dates = [start_date + timedelta(days=i) for i in range(365)]

data = []

for date in dates:
    day_of_week = date.strftime('%A')
    day_num = date.weekday()
    
    if day_num < 5:
        monto = np.random.randint(200, 301)
    else:
        monto = np.random.randint(3000, 4001)
    
    data.append({
        'fecha': date.strftime('%Y-%m-%d'),
        'dia_semana': day_of_week,
        'monto': monto
    })

df = pd.DataFrame(data)
df.to_csv('user_behavior.csv', index=False)
