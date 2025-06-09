import requests
import re
import json


#获取网页有效信息
def get_response(html_url):
    headers = {
        'referer':
        'https://www.bilibili.com/video/BV1px4y1s7sn/?spm_id_from=333.788.recommend_more_video.-1&vd_source=ef24d4c95bda2901f4664ce7f320ece3',
        'user-agent':
        'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36'
    }

    #使用get方式获取网页源代码
    #参数一为需要获取源代码的网址
    response = requests.get(url=html_url,headers=headers)
    return response

#获取视频数据
def get_video_info(html_url):
    #先获取网页源码
    response = get_response(html_url).text
    #根据源码数据进行正则表达式数据匹配
    html_data = re.findall('<script>window.__playinfo__=(.*?)</script>',response)[0]
    #将字典数据转化为json格式
    json_data = json.loads(html_data)
    #索引对应的json格式数据，获取视频文件存放网址
    video_url = json_data['data']['dash']['video'][0]['baseUrl']
    audio_url = json_data['data']['dash']['audio'][0]['baseUrl']
    #匹配文件中的title,用于视频文件命名
    title = re.findall('<title data-vue-meta="true">(.*?)</title>',response)[0]
    video_info = [video_url,audio_url,title]
    return video_info

#保存音视频文件
def save_video(video_info):
    #获取音视频文件原始二进制数据进行保存
    #content可以将数据转为二进制
    video_content = get_response(video_info[0]).content
    audio_content = get_response(video_info[1]).content
    with open("./video/" + video_info[2] + ".mp4",mode = 'wb') as f:
        f.write(video_content)
    print("视频已保存")

#url = "https://www.bilibili.com/video/BV1px4y1s7sn"
#video_info = get_video_info(url)
#save_video(video_info)
