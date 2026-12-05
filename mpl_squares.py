import matplotlib.pyplot as plt #pyplot是mpl库里的一个模块

input_values = [1,2,3,4,5] #如果不自己设置输入值，plot()默认第一个数据点对应的x坐标为0
squares = [1,4,9,16,25]

#figure是整个画布，一张图，fig只有一个；而ax则是画布里的绘画区域，可以有多个。
fig,ax = plt.subplots() #plt.subplots()默认生成1行1列的布局，也就是1个fig里只有1块绘图区。
ax.plot(input_values,squares,linewidth=3)

# 设置图题并给坐标轴加上标签
ax.set_title("Square Numbers",fontsize=24)
ax.set_xlabel("Value",fontsize=14)
ax.set_ylabel("Square of Value",fontsize=14)

# 设置刻度标记的样式
ax.tick_params(labelsize=14)

plt.show()