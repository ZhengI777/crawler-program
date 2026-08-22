
from lxml import etree
import requests
import os

# 创建 imgs 文件夹（如果不存在）
os.makedirs("imgs", exist_ok=True)

url = "https://bizhi1.com/"
headers = {
    "user-agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/147.0.0.0 Safari/537.36"
}

# 发请求
res = requests.get(url=url,headers=headers)
htmldata = etree.HTML(res.text)

imgs = htmldata.xpath('//img[@class="attachment-post-thumbnail size-post-thumbnail spc wp-post-image"]')

for i in imgs:
    img_url = i.xpath('./@src')[0]
    img_name = i.xpath('./@alt')[0]
    resimg = requests.get(url=img_url,headers=headers)

    with open(f"imgs/{img_name}.png","wb") as f:
        f.write(resimg.content)

print("下载完毕")







