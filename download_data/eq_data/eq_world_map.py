import plotly.express as px
import pandas as pd
import math

from pathlib import Path # Path是一个类，能将路径做成一个对象，使路径能在自己身上完成各种方法。
import json #导入json库

# 将数据作为字符串读取并转换为python对象
path = Path('download_data/eq_data/all_month.geojson') #创建了一个path对象
contents = path.read_text(encoding='utf-8') # “_read”：以文本形式，把整个文件内容一次性读出来，返回一个（一行）超长的字符串（此时还是json格式的字符串） 。
all_eq_data = json.loads(contents) # “loads:load string”，将文件的json格式字符串转换为python对象；json的{}对象就变成python里的字典。所以all_eq_data就是一个多层嵌套的大字典。

# 查看数据集中的所有地震
all_eq_dicts = all_eq_data['features'] # 提取键'features'对应的值，数据集里对应的值是一个大列表。包含了10551次地震的全部数据。一个地震的相关数据就是列表中的一个字典（元素）：因此该变量取名就叫做“所有的地震字典”

mags, titles, lons, lats = [], [], [], []
for eq_dict in all_eq_dicts: #遍历每一个地震字典
    mag = eq_dict['properties']['mag']
    '''# 守卫子句：多个连续的if语句，每个检查维度都是独立的，可随时添加删除任一条件。
    if mag is None: #None用is来判断
        continue

    if mag < 0:
        continue

    if isinstance(mag, float) and math.isnan(mag): #先判断是不是浮点数，在判断是不是'nan'
        continue
'''
    title = eq_dict['properties']['title']
    lon = eq_dict['geometry']['coordinates'][0] #经度
    lat = eq_dict['geometry']['coordinates'][1] #纬度
    mags.append(mag)
    titles.append(title) 
    lons.append(lon) 
    lats.append(lat) 

data = pd.DataFrame(data=zip(lons,lats,titles,mags),columns=['经度','纬度','位置','震级']) # 用pandas创建一个DataFrame（数据表格），使后续plotly取值更规范方便。其中zip（）是把几个列表中的元素按位置一一配对，形成一行行数据，columns是起表头名。整体类似于转置的效果

# 删掉震级为空（None/nan）的行
data = data.dropna(subset=['震级']) # drop+na(not available,缺失值)，把表格中含有空值的行删掉，返回一张新表格，要重新赋值给data来刷新。

# 删掉震级为负的行
data = data[data['震级']>=0] # “data['震级']>=0”将震级这一列表进行判断>=0，每个值返回True/False，最后得到一个元素全是True/False的列表。最后data[TF列表]将保留True，删掉false的行（data[]实际就是表格（序列，比如字典、列表）取值的写法）。

fig = px.scatter(
    data,
    x='经度', 
    y='纬度',
    range_x=[-200,200],
    range_y=[-90,90],
    width=800,
    height=800,
    title='全球地震散点图',
    size='震级', #将data中的‘震级’字段提供给size参数即可
    size_max=10,
    color='震级',
    hover_name='位置',
)
fig.write_html('global_earthquakes.html')
fig.show()