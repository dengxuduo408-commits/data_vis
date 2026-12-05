import plotly.express as px

from die import Die

# 创建一个D6——六面骰子
die = Die()

# 掷几次骰子并把结果存储在一个列表中
results = []
for roll_num in range(1000): # roll_num这个循环变量定义了但是没使用是完全没问题的，它只负责计数，但记的这个数用不用就无所谓了。
    result = die.roll()
    results.append(result)

# 分析结果
frequencies=[]
poss_results = range(1,die.num_sides+1) #生成所有可能出现的结果，生成一个有序列表
for value in poss_results:
    frequency = results.count(value) # 调用count()方法，把results列表遍历一遍，数有多少个等于value的元素
    frequencies.append(frequency)

# 对结果进行可视化
title = "Results of Rolling One D6 1000 Times"
labels = {'x':'Result','y':'Frequency of Result'} # 创建一个字典
fig = px.bar(x=poss_results,y=frequencies,title =title,labels=labels)

fig.show() #让Plotly将生成的直方图渲染为HTML文件，在浏览器中打开。