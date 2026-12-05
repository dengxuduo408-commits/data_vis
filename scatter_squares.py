import matplotlib.pyplot as plt

x_values = range(1,1001)
y_values = [x**2 for x in x_values]

plt.style.use('seaborn-v0_8')
fig, ax = plt.subplots()
'''使用颜色映射(colormap)来表示一个渐变颜色。
参数c类似参数color,但其作用是将y坐标值列表关联到一组颜色映射上'''
ax.scatter(x_values,y_values,c=y_values,cmap=plt.cm.Blues,s=10) #x的坐标值、y的坐标值；常规的RGB定制颜色，用三个0~1的数字放在一个元组里。

# 设置图题并给坐标轴加上标签
ax.set_title("Square Number",fontsize=24)
ax.set_xlabel("Value", fontsize=14) 
ax.set_ylabel("Square of Value", fontsize=14) 

# 设置刻度标记的样式
ax.tick_params(labelsize=14)

# 设置每个坐标轴的取值范围
ax.axis([0,1100,0,1100000]) # axis()方法要求提供四个值：X轴的min和max以及Y轴的min和max
#刻度数如果不想用科学计数法，可用ax.ticklabel_format(style='plain')方法改为常规表示法。
plt.savefig('squares_plot.png',bbox_inches='tight') #文件将被存储到该文件所在目录中。第二个实参指定将绘图多余空白区域裁剪。

