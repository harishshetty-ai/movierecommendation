#!/usr/bin/env python
# coding: utf-8

# 

# In[23]:


import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


# In[24]:


links=pd.read_csv("C:\\Users\\Dell\\Downloads\\movies\\links.csv")
movies=pd.read_csv("C:\\Users\Dell\\Downloads\\movies\\movies.csv")
ratings=pd.read_csv("C:\\Users\\Dell\\Downloads\\movies\\ratings.csv")
tags=pd.read_csv("C:\\Users\\Dell\\Downloads\\movies\\tags.csv")


# In[ ]:





# In[25]:


links


# In[26]:


movies


# In[27]:


ratings


# In[28]:


tags


# In[29]:


movies.isnull().sum()


# In[30]:


print("MOVIES DATA")
print(movies.head())


# In[31]:


links.shape


# In[32]:


tags.shape


# In[33]:


print("\nRATINGS DATA")
print(ratings.head())

print("\nTAGS DATA")
print(tags.head())

print("\nLINKS DATA")
print(links.head())


# In[34]:


movies.info()


# In[35]:


ratings.info


# In[36]:


movies.isnull().sum()


# In[37]:


ratings.isnull().sum()


# In[38]:


tags.isnull().sum()


# In[39]:


data = pd.merge(
    ratings,
    movies,
    on="movieId"
)


# In[40]:


data["genres"] = data["genres"].str.split("|")
data = data.explode("genres")


# In[41]:


data = data[data["genres"] != "(no genres listed)"]


# In[42]:


# Create box plot
plt.figure(figsize=(14, 7))

sns.boxplot(
    data=data,
    x="genres",
    y="rating",
    color="skyblue"
)

plt.title("Movie Rating Distribution by Genre")
plt.xlabel("Movie Genres")
plt.ylabel("Ratings")

plt.xticks(rotation=45)
plt.grid(axis="y", alpha=0.3)

plt.tight_layout()
plt.show()


# In[ ]:





# 

# In[ ]:




