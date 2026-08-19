def analyze_latest(df):
    df["MA5"]=df["price"].rolling(5,min_periods=1).mean()
    df=df[['date','price','volume','change','pct_change','MA5']]
    last_price=df.iloc[-1]['price']
    last_MA5=df.iloc[-1]['MA5']
    result={}
    result["最新价格"]=float(last_price)
    result["最新MA5"]=float(last_MA5)
    
    if last_price>last_MA5:
        result["比较结果"]="当前价格高于5日均线"
    elif last_price<last_MA5:
        result["比较结果"]="当前价格低于5日均线"
    else:
        result["比较结果"]="当前价格等于5日均线"
    return df,result