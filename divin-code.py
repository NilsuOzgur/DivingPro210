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
first_dives = df[df['divin-no'] <=15]['sac']
last_dives = df[df['divin-no'] >(len(df)-15)]['sac']

#prints not neccecary
t_stat, p_val = stats.ttest_ind(first_dives, last_dives, equal_var=False)
if p_val< 0.05:
    print('H0 rejected')
else:
    print('H0 not rejected')

fig,ax = plt.subplots(1,3,figsize=(15,5))

first_dives.plot(kind='hist', ax=ax[0],bins= 10 )
ax[0].set_title('First 15 dive high stress')
ax[0].set_xlabel('SAC (bar/min)')

last_dives.plot(kind='hist', ax=ax[1],bins= 10 )
ax[1].set_title('Last 15 dive chill ')
ax[1].set_xlabel('SAC (bar/min)')

sns.kdeplot(first_dives, fill=True, ax=ax[2])
sns.kdeplot(first_dives, fill=True, ax=ax[2])
ax[2].set_title(f'Distribution p={p_val:.4f} ')
ax[2].set_xlabel('SAC (bar/min)')
ax[2].legend()

plt.tight_layout()
plt.show()

#cont from reg
