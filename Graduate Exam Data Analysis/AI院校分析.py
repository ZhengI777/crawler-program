import pandas
from 数据分析服务 import ai_fenxi_and_report

df = pandas.read_csv('各院校历年数据采集.csv')
xuexiao = df.groupby('学校')
for i in xuexiao:
    print(i[0])

xxname = input('请输入您想选择的院校:')
zhuanye_list = xuexiao.get_group(xxname)['专业'].tolist()

for i in zhuanye_list:
    print(i)
zyname = input('请输入专业名称:')
#计算并展示目标院校的历年平均分数线
xuesheng_data = xuexiao.get_group(xxname)
#筛选专业的列值
zhuanye_data = xuesheng_data[xuesheng_data['专业']==zyname]
#取该专业的平均分
pingjunfen = zhuanye_data['总分'].mean()
print(f'{xxname}的{zyname}历年平均分数线：{pingjunfen:.1f}分')

fenshu = float(input('请您输入您的预估分数:'))

#调用AI分析，控制台输出结果，生成HTML报告，自动打开浏览器
jieguo = ai_fenxi_and_report(xxname,zyname,fenshu)

