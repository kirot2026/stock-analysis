import matplotlib.pyplot as plt
import pandas as pd 
def compare_stock(df):
    df['previous_price']=df.groupby('stock')['price'].shift(1)
    df['change']=df['price']-df['previous_price']
    df['per_change']=df['change']/df['previous_price']
    df=df[['date','stock','price','volume','change','per_change']]
    for stock,group in df.groupby("stock"):
        plt.plot(group["date"],group['per_change'],label=stock) 
        plt.axhline(0,linestyle='--')
    plt.legend()
    plt.show()
    return df