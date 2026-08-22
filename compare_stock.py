import matplotlib.pyplot as plt
import pandas as pd 
plt.rcParams["font.sans-serif"] = ["Arial Unicode MS"]
plt.rcParams["axes.unicode_minus"] = False

def compare_stock(df):
    df['previous_price']=df.groupby('stock')['price'].shift(1)
    df['price_change']=df['price']-df['previous_price']
    df['per_change']=df['price_change']/df['previous_price']
    df=df[['date','stock','price','volume','previous_price','price_change','per_change']]
    rate_list=[]
    name_list=[]
    volume_list=[]
    plt.figure(figsize=(16,6))
    for stock,group in df.groupby('stock'):
        name_list.append(stock)
        yield_rate=float((group['price'].iloc[-1]-group['price'].iloc[0])/group['price'].iloc[0])
        rate_list.append(yield_rate)
        average_volume=group['volume'].mean()
        volume_list.append(average_volume)
        plt.plot(group['date'],group['per_change'],label=stock)
    plt.title("多只股票涨跌幅对比图")
    plt.xlabel("日期")
    plt.ylabel("涨跌幅")
    plt.xticks(rotation=45)
    plt.axhline(0,linestyle='--')
    plt.grid(True)
    plt.legend()
    plt.show()
    rate_df=pd.DataFrame({'股票名称':name_list,'区间收益率':rate_list,'平均成交量':volume_list})
    rate_df=rate_df.sort_values('区间收益率',ascending=False).reset_index(drop=True)
    rate_df["排名"] = rate_df.index + 1
    rate_df=rate_df[['排名','股票名称','区间收益率','平均成交量']]
    result=rate_df.to_dict('records')
    return df,result