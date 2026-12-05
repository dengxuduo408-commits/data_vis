import matplotlib.pyplot as plt

from Random_walk.random_walk import RandomWalk

# 只要程序处于活动状态，就不断的模拟随机游走
while True:
    #创建一个Randwalk实例
    rw=RandomWalk(50000) # 创建一个Randwalk实例并将其存储到rw中
    rw.fill_walk()

    #将所有的点都绘制出来
    plt.style.use('classic')
    fig, ax = plt.subplots(figsize=(15,9)) #创建绘图时向subplots传递参数figsize（一个元组），以指定生成图形尺寸
    point_numbers = range(rw.num_points)
    ax.scatter(rw.x_values,rw.y_values,c=point_numbers,cmap=plt.cm.Blues,edgecolors='none',s=1) # 将随机游走包含的所有x、y坐标传递
    ax.set_aspect('equal') # x 轴上，数值差 `100` 的两点，在画面横向占一段距离；y 轴上，数值差 `100` 的两点，在画面纵向占一模一样长的距离。

    # 突出起点和终点
    ax.scatter(0,0,c='green',edgecolors='none',s=50)
    ax.scatter(rw.x_values[-1],rw.y_values[-1],c='red',edgecolors='none',s=75)

    # 隐藏坐标轴
    ax.get_xaxis().set_visible(False) #ax.get_xaxis()返回坐标轴，再对坐标轴调用 set_visible() 方法
    ax.get_yaxis().set_visible(False)

    plt.show()

    keep_running = input('Make another walk? (y/n):') # 关闭查看器后在终端提问
    if keep_running == "n":
        break