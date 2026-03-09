import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score, mean_absolute_error


class SupervisedLearning:
    def __init__(self):
        df = pd.read_csv('Data.csv')
        self. df = (df.head())
        self.df = (df.info())
        self.df = (df.describe())
        self.df = (df.isnull().sum())
        self.df = df
        self.X= df
        self.y = df
        self.X_train= self.X_train
        self.y_train= self.y_train
        self.X_test= self.X_test
        self.y_test= self.y_test


    def load_data(self, path):
        df = pd.read_csv(path)
        return df

    def preprocessing(self):





def main():
    df = SupervisedLearning("Data.csv")
    df = load_data(df)
    df= preprocessing(df)



