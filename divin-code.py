import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.metrics import (mean_squared_error, r2_score,accuracy_score, confusion_matrix, classification_report)

np.random.seed(42)
sns.set_style('darkgrid')

cols = ['loc', 'init-air', 'rem-air' , 'dept', 'time']
df = pd.read_csv('divin-info.csv', names =cols)

df= df.dropna().copy()

df['divin-no']= np.arrange(1,len(df)+1)

df['consumed-air']= df['init-air'] - df['rem-air']
df['pressure'] = (df['dept'] / 10) +1

df['sac'] = df['consumed-air'] / (df['time'] * df['pressure'])

#cont from hypot testin