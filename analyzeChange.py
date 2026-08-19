def analyze_change(df):
   df['change']=df['price']-df['price'].shift(1)
   df['pct_change']=df['change']/df['price'].shift(1)
   df=df[['date','stock','price','volume','change','pct_change']]
   i=0
   j=0
   for change in df['change']:
       if change>0:
          i=i+1
       elif change<0:
          j=j+1
   result={}
   result["上涨天数"]=int(i)
   result["下跌天数"]=int(j)
   result["上涨比例"]=float(i/(i+j))
   result["最大单日上涨"]=float(df['change'].max())
   result["最大单日下跌"]=float(df['change'].min())
   return df,result