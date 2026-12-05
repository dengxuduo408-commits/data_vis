import plotly.express as px

from die import Die

# 创建两个D6
die_1 = Die()
die_2 = Die(10)

# 掷几次骰子并把结果存储在一个列表中
results = []
for roll_num in range(50000): # roll_num这个循环变量定义了但是没使用是完全没问题的，它只负责计数，但记的这个数用不用就无所谓了。
    result = die_1.roll() + die_2.roll()
    results.append(result)

# 分析结果
frequencies=[]
max_result = die_1.num_sides + die_2.num_sides
poss_results = range(2,max_result+1) #生成所有可能出现的结果，生成一个有序列表
for value in poss_results:
    frequency = results.count(value) # 调用count()方法，把results列表遍历一遍，数有多少个等于value的元素
    frequencies.append(frequency)

# 对结果进行可视化
title = "Results of Rolling a D6 and a D10 50000 Times"
labels = {'x':'Result','y':'Frequency of Result'} # 创建一个字典
fig = px.bar(x=poss_results,y=frequencies,title =title,labels=labels)

#进一步定制图形
fig.update_layout(xaxis_dtick=1) #让x轴刻度间距为1

fig.write_html('dice_visual_d6d10.html') #让Plotly将生成的直方图保存为HTML文件。