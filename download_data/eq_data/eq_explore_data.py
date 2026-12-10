from pathlib import Path # Path是一个类，能将路径做成一个对象，使路径能在自己身上完成各种方法。
import json #导入json库

# 将数据作为字符串读取并转换为python对象
path = Path('download_data/eq_data/all_month.geojson') #创建了一个path对象
contents = path.read_text(encoding='utf-8') # “_read”：以文本形式，把整个文件内容一次性读出来，返回一个（一行）超长的字符串（此时还是json格式的字符串） 。
all_eq_data = json.loads(contents) # “loads:load string”，将文件的json格式字符串转换为python对象；json的{}对象就变成python里的字典。所以all_eq_data就是一个多层嵌套的大字典。

# 将数据文件转换为更易阅读的版本
path = Path('download_data/eq_data/readable_eq_data.geojson') #创建一个新路径对象，指定写入文件的路径。并且这里将变量path重新赋值了，覆盖了原来的。
readable_contents = json.dumps(all_eq_data,indent=4) #dump—s是导出字符串，正好和loads相反，是把python对象转成json格式的字符串。indent=4 控制缩进量，每往下一层嵌套，就缩进4个空格并换行。
path.write_text(readable_contents,encoding='utf-8')