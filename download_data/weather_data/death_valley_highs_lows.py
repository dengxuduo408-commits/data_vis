from pathlib import Path
import csv  #csv模块
from datetime import datetime

import matplotlib.pyplot as plt

path = Path('download_data/weather_data/death_valley_highs_lows.csv') #python找文件时是从终端当前目录出发去找
lines = path.read_text().splitlines() #splitlines()获取一个包含文件中各行的列表，再将这个列表赋给变量lines

reader = csv.reader(lines) #用以解析文件的各行，返回列表。
header_row = next(reader) # next()返回文件中的下一行（从开头开始）。因为只调用了一次，且是首次调用，所以这次得到的是文件第一行。

# 提取日期和最高温度和最低温度
dates,highs,lows = [],[],[]
for row in reader: #刚才已经读取了文件投行，这个循环将从第二行开始
    current_date = datetime.strptime(row[0],'%Y-%m-%d') #第一个实参传递日期，是字符串，第二个参数选定转换成的格式年月天
    try:
        high = int(row[1]) #每次循环都将索引为1（maxtemperature）的数据追加到highs里，将文件中的字符串格式转换为数值格式。
        low = int(row[3])
    except ValueError:
        print(f"Missing data for {current_date}")
    else:
        dates.append(current_date)
        highs.append(high) 
        lows.append(low)

# 根据最高温度绘图
plt.style.use('classic')
fig,ax = plt.subplots()
ax.plot(dates,highs,color='red',alpha=0.5) #将日期dates，最高温度highs列表传给plot()
ax.plot(dates,lows,color='blue',alpha=0.5) #实参alpha指定颜色的透明度
ax.fill_between(dates,highs,lows,facecolor='blue',alpha=0.1) #传递一组x坐标和两组y坐标，在两组y值之间填充颜色。

#设置绘图的格式 
title = "Daily High and Low Temperatures, 2021\nDeath Valley, CA" 
ax.set_title(title, fontsize=20)
ax.set_xlabel('',fontsize=13)
fig.autofmt_xdate() #绘制倾斜的日期标签，以免他们彼此重叠。
ax.set_ylabel("Temperature (F)", fontsize=13)
ax.tick_params(labelsize=13)

plt.show()