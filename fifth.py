import pandas as pd

data = {
    'Name': ['Amit', 'Riya', 'Karan', 'Sneha', 'Raj'],
    'Workout_Hours': [1, 2, 1.5, 2.5, 1],
    'Calories_Burned': [200, 350, 250, 400, 180],
    'Sessions': [2, 4, 3, 5, 2]
}

df = pd.DataFrame(data)
print(df)
an1=df['Calories_Burned'].mean()
print(an1)
ans2=df['Calories_Burned'].idxmax()
print(ans2)
an3=df['Calories_Burned'].idxmin()
print(an3)
an4=df['Workout_Hours'].max()
print(an4)
an5=df['Calories_Hours']=df['Calories_Burned']/df['Workout_Hours']
print(df)