import loadData
import analysis_input
import analyzeBasic
import analyzeChange
import analyzeVolume
import analyzeLatest
import drawCharts
import saveData
import compare_stock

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
       # 1. Basic stock information analysis（trading days, highest price, lowest price and average price）
       basic_result=analyzeBasic.analyze_basic(stock_df)
       #2.Stock price changement analysis(rising days,decline days,rising percentage,Maximum single-day gain,Maximum single-day decline)
       stock_df,change_result=analyzeChange.analyze_change(stock_df)
       #3.Stock trading volume analysis(Top 5 days by volume)
       volume_result=analyzeVolume.analyze_volume(stock_df)
       #4.Latest stock price analysis(latest price,latest MA5,comparison btween the two)
       stock_df,latest_result=analyzeLatest.analyze_latest(stock_df)
       #5.Stock chart(price&MA5;volumes;pct_change）
       drawCharts.draw_charts(stock_df)
       #6.Save data to json
       results={"股票名称":stock_name,"基本信息":basic_result,"涨跌分析":change_result,"成交量分析":volume_result,"最新行情":latest_result}
       saveData.save_json(results,'analysisData.json')
    elif num==2:
        df=loadData.load_data('stockData.csv')
        df,compare_result=compare_stock.compare_stock(df)
        saveData.save_json(compare_result,'compareData.json')
    elif num==3:
        break
