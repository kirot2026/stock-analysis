import loadData
import analysis_input
import analyzeBasic
import analyzeChange
import analyzeVolume
import analyzeLatest
import drawCharts
import saveData
import matplotlib.pyplot as plt
print("="*20)
a="股票历史行情分析系统"
print("1.分析单只股票\n2.比较股票\n3.退出")
print("="*20)
while True:
    num=analysis_input.input_num("输入操作序号(1~3):")
    if num==1:
       df=loadData.load_data('stockData.csv')
       stock_name=analysis_input.input_stock("请输入要分析的股票名称：",df)
       stock_df=df[df["stock"]==stock_name]
       #1.读取数据(数据行数,最高价及日期,最低价及日期,平均价)
       basic_result=analyzeBasic.analyze_basic(stock_df)
       #2.分析涨跌(上涨天数,下跌天数,上涨比例,最大单日上涨,最大单日下跌)
       stock_df,change_result=analyzeChange.analyze_change(stock_df)
       #3.排序(成交量最大的5天)
       volume_result=analyzeVolume.analyze_volume(stock_df)
       #4最新价格(最新价格,最新MA5,当前价格与MA5关系)
       stock_df,latest_result=analyzeLatest.analyze_latest(stock_df)
       #print(df.to_string(formatters={"pct_change": "{:.2%}".format}))
       #5画图（图一价格+MA5，图二成交量，图三涨跌幅）
       drawCharts.draw_charts(stock_df)
       #6保存数据至json文件
       results={"基本信息":basic_result,"涨跌分析":change_result,"成交量分析":volume_result,"最新行情":latest_result}
       saveData.save_json(results,'analysisData.json')
    elif num==2:
        df=loadData.load_data('stockData.csv')
        for stock,group in df.groupby("stock"):
            group['change_price']=group['price']-group['price'].shift(1)
            group['pct_change']=group['change_price']/group['price'].shift(1)
            plt.plot(group["date"],group["pct_change"],label=stock) 
        plt.legend()
        plt.show()
    elif num==3:
        break
