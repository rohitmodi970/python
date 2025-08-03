import pandas as pd
import numpy as np
import seaborn as sns

df = pd.read_csv("D:\\PYTHON\\SEM4\\data analysis\\student-dataset.csv")
#! understanding the data
print(df.head())
# print(df.tail())
# print(df.shape)
# print(df.describe())
# print(df.columns)
# print(df.nunique())
# print(df['gender'].nunique())

#cleaning the data
# print(df.isnull().sum())

student = df.drop(['ethnic.group','latitude','longitude','refletter.rating','coverletter.rating','name','nationality','city','gender'], axis=1)
# print(student.head())

#relationship analysis

corelation =student.corr()
sns.heatmap(corelation , xticklabels=corelation.columns,yticklabels=corelation.columns,annot=True)
print(sns.pairplot(student))

sns.relplot(x = 'math.grade',y = 'english.grade',hue='id',data = student)