from random import choice #choice是一个函数，功能是从一个列表里随机挑一个元素出来。

class RandomWalk:
    '''一个生成随机游走数据的类'''

    def __init__(self,num_points=5000): #init前后两条英语下划线；self代表具体对象自己，该方法在创建具体对象时会自动运行
        '''初始化随机游走的属性'''
        self.num_points = num_points   #self.xxx都是这个对象自己的属性，这里把传进来的num_points保存成对象自己的属性

        # 所有随机游走都始于（0，0）
        self.x_values = [0]
        self.y_values = [0]

    def get_step(self): #以下都是类的方法
        '''决定前进的方向以及沿这个方向前进的距离 '''
        direction = choice([1,-1])  #choice()函数在-1、1之间随机选择一个数字
        distance = choice([0,1,2,3,4])  #这里的两个函数前面都不用加self.,只有后续要用到“实例对象.该函数”的情况时，才加self.。这里只是临时局部变量。
        step = direction * distance  
        return step

    def fill_walk(self):
        '''计算随机游走包含的所有点'''

        # 不断游走，直到列表达到指定地点长度
        while len(self.x_values) < self.num_points :
            x_step = self.get_step()  #在类的内部，想调用【自己身上的另一个方法】，必须通过self.来调用。           
            y_step = self.get_step()

            #拒绝原地踏步
            if x_step == 0 and y_step == 0 :
                continue # 立刻跳过本循环后续代码，回到循环最开始，开启下一次循环。

            #计算下一个点的x坐标值和y坐标值
            x = self.x_values[-1] + x_step #注意是求坐标值！
            y = self.y_values[-1] + y_step

            self.x_values.append(x) # 追加到末尾
            self.y_values.append(y)
