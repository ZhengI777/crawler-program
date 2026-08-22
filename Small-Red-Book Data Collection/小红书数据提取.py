import time
import random
import os
from DrissionPage import ChromiumPage
import csv

datas = []

while True:
    word = input('[System]请输入爬取内容(输入exit即停止)>')
    if word == 'exit':
        break
    else:
        datas.append(word)

time.sleep(0.5)
number_2 = int(input('[System]请输入滑动次数>'))

for data in datas:

    time.sleep(0.2)
    print('[System]接受指令成功')
    # 创建文件夹
    file_name = 'file'
    if os.path.exists(file_name):
        pass
    else:
        os.makedirs(file_name)

    # 创建浏览器对象
    page = ChromiumPage()
    page.listen.start('https://so.xiaohongshu.com/api/sns/web/v2/search/notes', method='POST')
    page.get(f'https://www.xiaohongshu.com/search_result_ai?keyword={data}&source=web_explore_feed')

    try:
        page.ele('xpath://button[@class="xhs-ai-chat-header__close"]').click()
        print('[System]成功关闭AI弹窗')
    except Exception as e:
        print('[System]error')

    # 二维列表
    allData = []

    time.sleep(3)
    for i in range(number_2):
        print(f'滚动的第{i + 1}次')
        page.scroll.to_bottom()
        time_1 = random.randint(1, 2)
        time.sleep(time_1)
        res = page.listen.wait()
        result = res.response.body
        items = result['data']['items']

        for item in items:
            try:
                # 取id,token,name,title,avatar and so on.
                id = item['id']
                token = item['xsec_token']
                title = item['note_card']['display_title']
                name = item['note_card']['user']['nickname']
                avatar = item['note_card']['user']['avatar']

                # 点赞、收藏、评论，分享数
                comment_count = item['note_card']['interact_info']['comment_count']
                shared_count = item['note_card']['interact_info']['shared_count']
                liked_count = item['note_card']['interact_info']['liked_count']
                collected_count = item['note_card']['interact_info']['collected_count']

                # 先增加一行标题
                allData.append(
                    [id, token, title, name, avatar, liked_count, collected_count, comment_count, shared_count])
            except Exception as e:
                print('[System]错误代码>', e)

    page.quit()

    with open(f'{data}数据.csv', 'w', newline="", encoding='utf-8-sig') as f:
        cf = csv.writer(f)
        cf.writerow(['id', 'token', '标题', 'name', '头像', '点赞', '收藏', '评论', '分享'])
        cf.writerows(allData)
    print('[System]数据已获取')