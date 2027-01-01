import requests, hashlib,os

UA = "Mozilla/5.0 (Windows NT 10.0; WOW64) AppleWebKit/537.36 (KHTML, like Gecko) ai_client/1.07.136 Chrome/89.0.4389.128 Electron/12.0.18 Safari/537.36"

def create_path(file_path):
    if not os.path.exists(file_path):
        os.makedirs(file_path)

def download_m3u8_segments(m3u8_url, name, output_dir):
    # 发送 HTTP 请求获取 M3U8 文件内容
    headers = {
        "user-agent": UA
    }
    response = requests.get(m3u8_url, headers=headers)
    m3u8_content = response.text
    # 保存 M3U8 文件到本地
    with open(os.path.join(output_dir, name + ".m3u8"), 'w') as f:
        f.write(m3u8_content)

# doLogin 登录获得 access-token 
def getAccessToken(name, passwd, hashed = False):
    login_url = "https://www.aiwenyun.cn/custom/usr/doLogin"
    login_headers = {
        "user-agent": UA,
        "device": "pc",
        "platform": "ai",
        "access-token": "previewToken",
        "Content-Type": "application/json",
        "version": "5.74.1066",
        "accept": "*/*",
        "Sec-Fetch-Site": "cross-site",
        "Sec-Fetch-Mode": "cors",
        "Sec-Fetch-Dest": "empty",
        "Accept-Encoding": "gzip, deflate",
        "Accept-Language": "zh-CN",
        "Connection": "keep-alive"
    }
    if not hashed:
        passwd = hashlib.md5(passwd.encode()).hexdigest()
    login_payload = {
        "clientVersion" : "5.74.1066",
        "deviceId" : "windows-456aeb9f-e469-4594-8fa9-1cd59aeadd33",
        "deviceName" : "ICER233",
        "loginName" : name,
        "name" : name,
        "osInfo" : "Intel(R) Core(TM) i7-14650HX 31.72G 21.70G Windows_NT10.0.26300 ia32 ",
        "passwd" : passwd,
        "rawName" : name,
        "role" : 1,
        "systemInfo" : "10.0.26300 ia32 1.07.136",
        "version" : "12.0.18_5.74.1066"
    }


    response = requests.post(login_url, headers=login_headers, json=login_payload, verify=False)
    #print(response.text)
    access_token = response.json()["obj"]["access_token"]
    return access_token

# 获得回放列表
def getRecordList(access_token):
    reclist_url = "https://www.aiwenyun.cn/liveclassgo/api/v1/history/listRecord"
    reclist_headers = {
        "user-agent": UA,
        "platform": "ai",
        "device": "pc",
        "version": "5.74.1066",
        "access-token": access_token,
        "content-type": "application/json",
        "accept": "*/*",
        "sec-fetch-site": "cross-site",
        "sec-fetch-mode": "cors",
        "sec-fetch-dest": "empty",
        "accept-encoding": "gzip, deflate, br",
        "accept-language": "zh-CN",
    }
    reclist_payload = {
        "dateFrom": 1300000000000,
        "dateTo":   1899999999000,
        "indexStart": 0,
        "pageSize": 50000
    }

    response = requests.post(reclist_url, headers=reclist_headers, json=reclist_payload, proxies={"http": None, "https": None}, verify=False)

    record_list = list(response.json()["obj"]["list"])
    # print(record_list)
    return record_list

# if __name__ == '__main__':
#     passwd = ""
#     name = ""
#     output_dir = "./output_m3u8/"
#     name_dict = {}
#     access_token = getAccessToken(name, passwd)
#     record_list = getRecordList(access_token)
#     create_path(output_dir)

#     # 同步下载每个 m3u8 文件
#     for record_ in record_list:
#         addr = "https://filecdn.plaso.cn/liveclass/plaso/" + record_["fileCommon"]["location"] + "/ts1/t.m3u8"
#         name = record_["shortDesc"]
#         try:
#             name_dict[name] += 1
#         except: 
#             name_dict[name] = 0
#         print(name, ": ", addr)
#         download_m3u8_segments(addr, name, output_dir)
