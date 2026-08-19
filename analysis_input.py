def input_num(message):
    while True:
        try:
            value=int(input(message))
            if value>0 and value<4:
               return value   
            else:
                print("请输入数字1~3:")  
                continue
        except ValueError:
            print("请输入数字1~3:")

def input_stock(message,df):
    while True:
        stock_name=input(message)
        if stock_name in df["stock"].values:
           return stock_name
        else:
           print("没有找到这只股票，请重新输入。")
