import matplotlib.pyplot as plt
plt.rcParams["font.sans-serif"] = ["Arial Unicode MS"]
plt.rcParams["axes.unicode_minus"] = False
def draw_charts(df):
    fig,axes=plt.subplots(3,1,figsize=(15,6))
    axes[0].plot(df["date"],df["price"],label='股价')
    axes[0].plot(df["date"],df['MA5'],label='MA5')
    axes[0].legend()
    axes[0].set_ylabel('价格')
    axes[0].set_title('股价及MA5')
    axes[0].tick_params(axis='x', rotation=45)
    axes[1].bar(df["date"],df["volume"])
    axes[1].set_ylabel('成交量')
    axes[1].set_title('成交量')
    axes[1].tick_params(axis='x', rotation=45)
    axes[2].bar(df['date'],df['pct_change'])
    axes[2].axhline(0, linewidth=0.8)
    axes[2].set_ylabel('涨跌幅')
    axes[2].set_xlabel('日期')
    axes[2].set_title('涨跌幅度')
    axes[2].tick_params(axis='x', rotation=45)
    plt.tight_layout()
    plt.show()