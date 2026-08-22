from DrissionPage import ChromiumPage
import requests
import re
import os
import time
from moviepy import VideoFileClip, AudioFileClip

def download_video_from_html(html, save_dir="视频文件"):
    headers = {
        "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/147.0.0.0 Safari/537.36",
        # "cookie": "你的Cookie",
        "referer": "https://www.bilibili.com/"
    }

    #提取标题
    title_match = re.findall(r'<h1[^>]*>(.*?)</h1>', html, re.S)
    title = title_match[0].strip() if title_match else "未命名视频"
    #去除 B站标题后缀
    title = re.sub(r'[_-][bB]ilibili.*$', '', title)
    title = re.sub(r'[_\-]*哔哩哔哩.*$', '', title)
    # 去除非法字符
    title = re.sub(r'[\/:*?"<>|]', '', title)
    print(f"[System] 标题: {title}")

    #提取音视频链接
    url_pattern = r'"baseUrl":"(.+?)"'
    urls = re.findall(url_pattern, html)
    if len(urls) < 2:
        print("[Error] 未找到视频/音频链接，可能页面未完全加载或 cookie 失效")
        return False

    video_url = urls[0]
    audio_url = urls[-1]

    #创建保存目录
    os.makedirs(save_dir, exist_ok=True)

    #下载视频（无声音）
    print("[System] 正在下载视频流...")
    resp_video = requests.get(video_url, headers=headers)
    video_path = os.path.join(save_dir, f"{title}.mp4")
    with open(video_path, "wb") as f:
        f.write(resp_video.content)

    #下载音频
    print("[System] 正在下载音频流...")
    resp_audio = requests.get(audio_url, headers=headers)
    audio_path = os.path.join(save_dir, f"{title}.mp3")
    with open(audio_path, "wb") as f:
        f.write(resp_audio.content)

    #合并
    print("[System] 正在合并音视频...")
    try:
        video_clip = VideoFileClip(video_path)
        audio_clip = AudioFileClip(audio_path)
        final_clip = video_clip.with_audio(audio_clip)
        merged_path = os.path.join(save_dir, f"{title}_merged.mp4")
        final_clip.write_videofile(merged_path, verbose=False, logger=None)
        final_clip.close()
        audio_clip.close()
        video_clip.close()

        #替换原文件
        os.remove(video_path)
        os.remove(audio_path)
        final_path = os.path.join(save_dir, f"{title}.mp4")
        os.rename(merged_path, final_path)
        print(f"[System] ✅ 下载完成！文件保存在：{final_path}")
        return True
    except Exception as e:
        print(f"[Error] 合并失败：{e}")
        return False

if __name__ == "__main__":
    # 用户输入链接
    print('例如 https://www.bilibili.com/video/BV1xx...')
    url = input("[System] 请输入 B站视频链接: ").strip()
    if not url:
        print("[Error] 链接不能为空")
        exit()

    # 使用 DrissionPage 获取动态渲染后的 HTML
    print("[System] 正在加载页面，请稍候...")
    page = ChromiumPage()
    page.get(url)
    # 等待视频信息加载
    time.sleep(3)
    # 获取渲染后的完整 HTML
    html = page.html
    page.quit()

    # 调用下载函数
    success = download_video_from_html(html)
    if success:
        print("[System] 任务结束")
    else:
        print("[System] 下载失败，请检查 cookie 或网络")