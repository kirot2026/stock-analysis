import pandas as pd 
df=pd.read_csv('stockData.csv')
#1.读取数据
print(f"行数：{df.shape[0]}")
print(f"最高价：{df['price'].max()}")
print(f"最低价：{df['price'].min()}")
print(f"平均价：{df['price'].mean():.2f}")
max_row=df[df['price']==df['price'].max()]
max_date=max_row['date'].iloc[0]
print(f"最高价对应日期:{max_date}")
min_row=df[df['price']==df['price'].min()]
min_date=min_row['date'].iloc[0]
print(f"最低价对应日期:{min_date}")
#2.分析涨跌
df['change']=df['price']-df['price'].shift(1)
df['pct_change']=df['change']/df['price'].shift(1)
df=df[['date','price','volume','change','pct_change']]
print(df.to_string(formatters={"pct_change": "{:.2%}".format}))
i=0
j=0
for change in df['change']:
    if change>0:
        i=i+1
    elif change<0:
        j=j+1
print(f"上涨天数：{i}")
print(f"下跌天数：{j}")
print(f"上涨比例：{i/(i+j):.2%}")
max_change=df['change'].max()
min_change=df['change'].min()
print(f"最大单日上涨:{max_change:.2f}")
print(f"最大单日下跌:{min_change:.2f}")
#3.筛选
print("价格超过120的日期：")
print(df.loc[df['price']>120,"date"].to_list())
print("上涨超过3的日期：")
print(df.loc[df['change']>3,"date"].to_list())
print("成交量超过1500的日期：")
print(df.loc[df['volume']>1500,"date"].to_list())
#4.排序
sorted_df=df.sort_values('volume',ascending=False)
rows=sorted_df.head(5)
print(f"成交量最大的5天：{rows['date'].to_list()}")