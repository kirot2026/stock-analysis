def analyze_basic(df):
    result={}
    result["数据行数"]=int(df.shape[0])
    result["最高价"]=float(df['price'].max())
    result["最低价"]=float(df['price'].min())
    result["平均价"]=float(df['price'].mean())
    result["最高价对应日期"]=df.loc[df['price']==df['price'].max(),'date'].iloc[0]
    result["最低价对应日期"]=df.loc[df['price']==df['price'].min(),'date'].iloc[0]
    return result