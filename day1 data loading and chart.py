#!/usr/bin/env python
# coding: utf-8

# In[1]:


import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns 
import os
sns.set_style("whitegrid")


# In[2]:


df=pd.read_csv("C:\\Users\\Dell\\Downloads\\p19.csv",encoding="latin1")
df


# In[3]:


df.shape


# In[4]:


df.head()


# In[5]:


df.info()


# In[6]:


df.describe()


# In[7]:


df.isnull().sum()


# 

# In[8]:


df=df[['v1','v2']]
df.columns=['label','message']


# In[9]:


df['length']=df['message'].str.len()
df['word_count']=df['message'].str.len()
df['is_spam']=(df['label']=='spam')


# In[15]:


plt.figure(figsize=(8,5))
sns.histplot(data=df,x="length",hue="label",bins=50,kde=True)
plt.title("Histogram:Message Length-spam vs ham")
plt.xlabel("Message Length(characters)")
plt.ylabel("Count")
plt.show()


# In[11]:


plt.figure(figsize=(8,5))
sns.boxplot(data=df,y="length",x="label")
plt.title("Boxplot:Message Length-spam vs ham")
plt.xlabel("Label(ham=normal,spam=spam)")
plt.ylabel("Message Length")
plt.show()


# In[12]:


plt.figure(figsize=(6,4))
sns.heatmap(df[['length','word_count','is_spam']].corr(),annot=True,cmap='coolwarm',fmt='.2f')
plt.title("Heatmap:correlation")
plt.show()


# In[13]:


plt.figure(figsize=(6,4))
sns.countplot(data=df,x="label",hue="label",palette="Set2")
plt.title("Countplot:Ham vs Spam Message")
plt.xlabel("Label")
plt.ylabel("Count")
plt.show()


# In[ ]:




