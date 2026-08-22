from DrissionPage import ChromiumPage
import csv
import time

# 定义空列表
all_datas = []

# 定义要搜索的关键词列表
input_works = []
while True:
    works = input('[System]请输入爬取内容(输入exit即停止)>')
    if works == 'exit':
        break
    else:
        input_works.append(works)

# 遍历每个关键词进行爬取
for keyword in input_works:
    # 为每个关键词创建独立的浏览器对象
    page = ChromiumPage()
    # 设置每个关键词要爬取的最大页数
    page_count = 2

    page.get('https://www.zbj.com/')
    page.ele('xpath://input[@class="j-header-kw"]').input(keyword)
    page.ele('xpath://button[@class="btn-search"]').click()
    page.wait(5)
    new_page = page.latest_tab

    # 点击"任务"分类标签，筛选出任务类型的需求
    new_page.ele('xpath://div[@class="tabs"]/a[3]').click()

    # 从第1页到第page_count页循环，每页提取任务数据
    for p in range(1, page_count + 1):
        new_page.wait(10)
        # 定位所有任务卡片元素，返回一个元素列表
        items = new_page.eles('xpath://div[@class="card-item-single"]')
        # 循环遍历每个任务卡片，提取详细信息
        for i in items:  # i 代表当前遍历的任务卡片元素
            # 提取任务标题
            title = i.ele('xpath:.//span[@class="task-names"]').text
            # 提取任务价格
            price = i.ele('xpath:.//div[@class="total-money"]').text
            # 提取需求分类
            classify = i.ele('xpath:.//span[@class="depict-refer"]').text
            # 提取任务描述
            content = i.ele('xpath:.//div[@class="contents-text"]').text
            # 提取任务状态（进行中/已完结）
            try:
                status = i.ele('xpath:.//span[@class="status-box"]').text
            except:
                status = i.ele('xpath:.//span[@class="status-box orange"]').text
            # 提取任务详情页面的URL链接
            url = i.ele('xpath:./a/@href')

            # 将当前任务的数据字典添加到全局数据列表中
            all_datas.append([keyword, title, status, price, classify, content, url])
        time.sleep(1)
    page.quit()

with open("猪八戒网站数据.csv","w",newline="",encoding="utf-8") as f:
    cf = csv.writer(f)
    # 表头
    cf.writerow(["关键词","标题","状态","价格","需求分类","描述","详情链接"])
    # 要存的数据
    cf.writerows(all_datas)

print(f"数据爬取完成！共获取 {len(all_datas)} 条任务数据，已保存到 csv文件")