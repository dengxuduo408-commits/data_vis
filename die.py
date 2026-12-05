from random import randint

class Die:
    '''表示一个骰子的类'''

    def __init__(self,num_sides=6):
        '''骰子默认是6面的'''
        self.num_sides = num_sides

    def roll(self):
        '''返回一个介于1和骰子面数之间的随机值'''
        return randint(1,self.num_sides) #randint()函数返回起始值、终止值或介于两者之间的任意整数。