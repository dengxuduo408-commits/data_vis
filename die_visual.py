from die import Die

# 创建一个D6——六面骰子
die = Die()

# 掷几次骰子并把结果存储在一个列表中
results = []
for roll_num in range(100): # roll_num这个循环变量定义了但是没使用是完全没问题的，它只负责计数，但记的这个数用不用就无所谓了。
    result = die.roll()
    results.append(result)

# 分析结果
frequencies=[]
poss_results = range(1,die.num_sides+1)
print(results)