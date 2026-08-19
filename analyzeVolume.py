def analyze_volume(df):
    sorted_df=df.sort_values('volume',ascending=False)
    rows=sorted_df.head(5)
    result={}
    result["成交量最大的5天"]=rows['date'].to_list()
    return result