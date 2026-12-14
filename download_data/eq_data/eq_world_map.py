import plotly.express as px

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
    title = eq_dict['properties']['title']
    lon = eq_dict['geometry']['coordinates'][0] #经度
    lat = eq_dict['geometry']['coordinates'][1] #纬度
    mags.append(mag)
    titles.append(title) 
    lons.append(lon) 
    lats.append(lat) 
    
fig = px.scatter(
    x=lons, 
    y=lats,
    labels={'x':'经度','y':'纬度'},
    range_x=[-200,200],
    range_y=[-90,90],
    width=800,
    height=800,
    title='全球地震散点图',
)
fig.write_html('global_earthquakes.html')
fig.show()