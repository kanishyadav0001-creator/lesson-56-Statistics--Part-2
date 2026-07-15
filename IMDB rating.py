import  pandas as pd
import numpy as np
import matplotlib.pyplot as plt 
import seaborn as sns

data = pd.read_csv('IMDB Dataset.csv')
print(data.head(5))

print(data.isnull().sum())

plt.hist(data['Runtime'])
plt.ylabel("Count pf movie")
plt.xlabel("Runtime")

plt.hist(data['IMDB_Rating'])
plt.ylabel("Count of movies")
plt.xlabel("IMDB Rating")

print(data['Runtime'].unique())

bins_rating = np.arange(8, 10, 0.20)
plt.hist(data['IMDB_Rating'], edgecolor='Black', bins=bins_rating, color='g')
plt.ylabel("Count of movies")
plt.xlabel("IMDB Rating")
plt.xticks(bins_rating)

plt.show()