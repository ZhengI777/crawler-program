import requests
import time
import random
import pandas as pd

number = int(input('请输入学校提取数量：'))
#确定目标地址
send_url="https://api.kaoyan.cn/pc/school/schoolList"
#请求头
send_h={
    "user-agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36",
    "referer":"https://www.kaoyan.cn/",
}

#post请求携带的参数
send_data={
    "page": 1,
    "limit": number,
    "province_id": "11",
    "type": "",
    "feature": "",
    "school_name": ""
}
#发post请求
res=requests.post(url=send_url,headers=send_h,data=send_data)
resdata=res.json()
#提取目标数据
xxlist=resdata["data"]["data"]
#定义空列表
all_data=[]

#循环学校信息
for xx in  xxlist:
    #学校名字
    xname=xx["school_name"]
    #学校id
    xid = xx["school_id"]
    for i in range(2023,2027):
        print(f'正在获取{xname}学校数据...')
    # 获取学校更详细信息
        url = "https://api.kaoyan.cn/pc/school/schoolScore"
        data = {
            "degree_type": "",
            "school_id": xid,
            "year":i
        }
        res = requests.post(url=url, headers=send_h, data=data)
        resdata = res.json()

        # 提取数据
        for x in resdata["data"]:
            data = {
                "学校": xname,
                "专业": x["name"],
                "代码": x["code"],
                "招生院系": x["depart_name"],
                "总分": x["total"],
                "政治": x["english"],
                "外语": x["politics"],
                "专业课一": x["special_one"],
                "专业课二": x["special_two"],
                "录取年份": x["year"]
            }
            all_data.append(data)

    time.sleep(random.randint(1,3))

#保存
df=pd.DataFrame(all_data)
df.to_csv("各院校历年数据采集.csv",index=False)


