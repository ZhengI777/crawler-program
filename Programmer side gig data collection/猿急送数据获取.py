from DrissionPage import ChromiumPage
import csv

all_datas = []
page = ChromiumPage()
# 设置每个关键词要爬取的最大页数
page_count = 5

for p in range(1, page_count + 1):
    page.get(f'https://www.yuanjisong.com/job/allcity/houduan/page{p}')

    # 等待10秒，确保页面完全加载
    page.wait(10)
    items = page.eles('xpath://div[@class="div_bg_color_fff div_padding_1 hover1 margin_bottom_1 "]')
    #提取详细信息
    for i in items:
        # 提取任务标题
        title = i.ele('xpath:.//b').text
        # 提取任务价格
        price = i.ele('xpath:.//span[@class="rixin-text-jobs font-size-8 margin-r-2"]').text
        # 提取需求分类
        classify = i.ele('xpath:.//div[@class="consultant_title margin_top_15"]/p[1]/span[3]').text
        # 提取任务描述
        content = i.ele('xpath:.//p[@class="margin_bottom_10"]').text
        # 提取任务状态文本
        status = i.ele('xpath:.//div[@class="weui_panel_bd margin_top_10"]').text
        # 提取任务详情页面的URL链接
        url = i.ele('xpath:.//div[@class="consultant_title margin_top_15"]/a/@href')
        # 将当前任务的数据字典添加到全局数据列表中
        all_datas.append(['后端工程师',title,status,price,classify,content,url])
page.quit()

with open("猿急送网站数据.csv","w",newline="",encoding="utf-8") as f:
    cf = csv.writer(f)
    # 表头
    cf.writerow(["关键词","标题","状态","价格","需求分类","描述","详情链接"])
    # 要存的数据
    cf.writerows(all_datas)

print(f"数据爬取完成！共获取 {len(all_datas)} 条任务数据，已保存到猿急送网站数据.csv")
