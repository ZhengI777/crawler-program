from DrissionPage import ChromiumPage
import time
import requests
import re
from moviepy import VideoFileClip, AudioFileClip
import os

def downloadVideo(restext):
    h = {
        "user-agent": "Mozilla/5.0 ...",
        # "cookie": "Your Cookie",
        "referer": "https://search.bilibili.com/all?"
    }

    # 提取标题
    title_match = re.findall(r'<h1[^>]*>(.*?)</h1>', restext, re.S)
    title = title_match[0].strip() if title_match else "未命名视频"
    title = re.sub(r'[_-][bB]ilibili.*$', '', title)
    title = re.sub(r'[_\-]*哔哩哔哩.*$', '', title)
    title = re.sub(r'[\/:*?"<>|]', "", title)
    print(f"[System]标题: {title}")

    # 提取音视频链接
    rule = r'"baseUrl":"(.+?)"'
    result = re.findall(rule, restext)
    if len(result) < 2:
        print("[Error] 未找到视频/音频链接，请检查页面源码是否完整")
        return
    videourl = result[0]
    audiourl = result[-1]

    # 创建目录
    path = "视频文件"
    os.makedirs(path, exist_ok=True)

    # 下载视频
    resvideo = requests.get(videourl, headers=h)
    with open(f"{path}/{title}.mp4", "wb") as f:
        f.write(resvideo.content)
    # 下载音频
    resaudio = requests.get(audiourl, headers=h)
    with open(f"{path}/{title}.mp3", "wb") as f:
        f.write(resaudio.content)

    # 合并
    try:
        video = VideoFileClip(f"{path}/{title}.mp4")
        audio = AudioFileClip(f"{path}/{title}.mp3")
        video = video.with_audio(audio)
        video.write_videofile(f"{path}/{title}_merged.mp4")
        video.close()
        audio.close()
        time.sleep(1)
        # 清理临时文件
        os.remove(f"{path}/{title}.mp4")
        os.remove(f"{path}/{title}.mp3")
        os.rename(f"{path}/{title}_merged.mp4", f"{path}/{title}.mp4")
        print("[System]合并成功")
    except Exception as e:
        print(f"[Error] 合并失败: {e}")

if __name__ == "__main__":
    datas = []

    while True:
        word = input('[System]请输入爬取内容 (输入 exit 结束) >')
        if word == 'exit':
            break
        datas.append([word])
        time.sleep(0.5)

    if not datas:
        print("没有输入任何搜索词，退出")
        exit()

    for data in datas:
        keyword = data[0]
        print(f'[System]开始处理关键词: {keyword}')
        page = ChromiumPage()
        page.get('https://www.bilibili.com')
        page.ele('xpath://input[@class="nav-search-input"]').input(keyword)
        page.ele('xpath://div[@class="nav-search-btn"]').click()
        newPage = page.latest_tab
        time.sleep(2)
        # 等待搜索结果加载
        # 点击“视频”标签（索引可能变化，建议使用文本定位）
        try:
            newPage.eles('xpath://div[@class="search-condition-row"]/button')[1].click()
        except:
            print("[Warning] 未找到视频筛选按钮，跳过")
        time.sleep(1)

        videoUrls = newPage.eles('xpath://div[@class="bili-video-card__wrap"]/a')
        for video in videoUrls:
            href = video.attr('href')
            if not href.startswith('http'):
                href = 'https:' + href if href.startswith('//') else 'https://www.bilibili.com' + href
            videoTab = page.new_tab(href)
            time.sleep(3)
            # 等待页面加载
            # 获取渲染后的完整 HTML
            html = videoTab.html
            downloadVideo(html)
            time.sleep(1)
            videoTab.close()

        page.quit()
        print(f'[System]已完成关键词 "{keyword}" 的下载')