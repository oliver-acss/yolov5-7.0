import sys
import torch
import cv2
import pc_video

from PySide6.QtWidgets import QMainWindow, QApplication, QFileDialog, QMessageBox
from PySide6.QtGui import QImage,QPixmap
from main_window_ui import Ui_MainWindow
from PySide6.QtCore import QTimer

def convert2QImage(img):
    height, width, channel = img.shape
    return QImage(img, width, height, width * channel, QImage.Format_RGB888)


class MainWindow(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super(MainWindow, self).__init__()
        self.setupUi(self)
        #程序运行前，将页面切换到第一页
        self.stackedWidget.setCurrentIndex(0)
        #信号与槽
        self.pushButton_image.clicked.connect(self.display_detect_image)
        #初始化模型
        self.model = torch.hub.load("./","custom","./yolov5s.pt",source = "local")
        #初始化摄像头
        self.cap = cv2.VideoCapture()
        #初始化摄像头
        self.camera_id = 0
        #摄像头的信号与槽绑定
        self.pushButton_open.clicked.connect(self.open_camera)
        self.pushButton_close.clicked.connect(self.close_camera)    
        #初始化摄像头采集数据的定时器
        self.camera_timer = QTimer()
        #设置定时器计数一次的间隔,参数单位为毫秒
        self.camera_timer.setInterval(30)
        #将定时器计数一次产生的timeout信号与槽函数绑定
        self.camera_timer.timeout.connect(self.show_camera_img)
        #模式初始化
        self.mode_init()
        #模型选择信号与槽
        self.pushButton_model.clicked.connect(self.choose_detect_model)
        #视频检测信号与槽
        self.pushButton_video.clicked.connect(self.video_choose)
        #初始化视频
        self.video = None
        #视频也要定时器来一张一张图片显示
        self.video_timer = QTimer()
        #设置定时器间隔
        #设置定时器信号与槽的视频图像显示函数
        self.video_timer.setInterval(300)
        self.video_timer.timeout.connect(self.video_image_display)
        #视频获取信号与槽绑定
        self.pushButton_get_video.clicked.connect(self.get_bilibili_video)
        

    #*模式初始化函数
    def mode_init(self):
        #使用combox控件显示程序的可选模式
        self.comboBox.addItem("图像检测")
        self.comboBox.addItem("摄像头实时检测")
        self.comboBox.addItem("视频检测")
        self.comboBox.addItem("网页视频获取")
        #将combox的页面变化信号进行槽函数绑定
        self.comboBox.currentIndexChanged.connect(self.mode_choose)


    #*通过combox的页面变化，进行程序模式切换
    def mode_choose(self): 
        #通过combox和stackwidget的页面值同步，进行stackwidget页面的指定
        # combox的页面值为多少，stackwidget的页面值就为多少
        mode_page = self.comboBox.currentIndex() #获取combox当前页面
        self.stackedWidget.setCurrentIndex(mode_page)
        #如果摄像头在开启状态下直接调用模式切换函数，就直接关闭摄像头
        if self.camera_timer.isActive():
            self.close_camera()
        #如果视频显示用的定时器未关闭就切模式，应该关闭
        if self.video_timer.isActive():
            self.label_video.clear()
            self.label_video_detect.clear()
            self.video_timer.stop()


    #1.图像选择函数，获取待检测图像路径，原始图像显示在ui界面
    def display_detect_image(self):
        print("图像检测")
        #需要设置可选文件类型
        path = QFileDialog.getOpenFileName(filter="*.jpg;*.png")
        #对元组的第一个成员索引就行
        #path = path[0]
        if path[0]:
            image_path = path[0]
            #print(path)
            #根据图像路径，将图像转化为QImage格式
            pic_qimage = QImage(image_path)
            #为了将图像显示在label上，需要将QImage转化为QPixmap
            pic_qpixmap = QPixmap.fromImage(pic_qimage)
            #将qpixmap格式的图像数据显示在lable上
            self.label_image.setPixmap(pic_qpixmap)
            #调用图像检测函数
            self.detect_image(image_path,self.label_image_detect)

    #2.图像检测函数，用处为显示图像检测结果,传参为图像路径参数
    def detect_image(self,img,place):
        result = self.model(img)
        #获取result图像的三位维矩阵
        #直接用render生成的是列表，需要索引取出
        result_array = result.render()[0]
        #将图像矩转化为QImage格式
        result_qimage = convert2QImage(result_array)  
        #参照图像显示函数，将QImage转化为QPixmapm，显示在label上
        result_qpixmap = QPixmap.fromImage(result_qimage)
        place.setPixmap(result_qpixmap)
        #切分检测结果
        self.plot_detect_information(result)

    #3.开启摄像头
    def open_camera(self):
        print("打开摄像头")
        self.cap.open(self.camera_id,cv2.CAP_DSHOW)
        #摄像头开启后，开启采集所用定时器
        self.camera_timer.start()

    #4.关闭摄像头
    def close_camera(self):
        print("关闭摄像头")
        self.cap.release()
        #关闭摄像头后，关闭采集所用定时器
        self.camera_timer.stop()
        #摄像头关闭后需要清空label
        self.label_cap.clear()
        self.label_cap_detect.clear()

    #5.摄像头采集函数
    def show_camera_img(self):
        #print("数据采集")
        #read函数返回两个值，第一个为bool值，第二个为图像数据 矩阵  
        ret,image_array = self.cap.read()
        if ret:
            #cv2 read函数返回的图像颜色通道为BGR要调成RGB
            image_array = cv2.cvtColor(image_array,cv2.COLOR_BGR2RGB)
            #矩阵转qimage
            pic_qimage = convert2QImage(image_array)
            #qimage转qpixmap
            pic_qpixmap = QPixmap.fromImage(pic_qimage)
            self.label_cap.setPixmap(pic_qpixmap)
            #摄像头检测，将image_array传入图像检测函数
            self.detect_image(image_array,self.label_cap_detect)

    #6.模型选择函数
    def choose_detect_model(self):
        print("模型选择")
        #使用文件操作获取所选模型文件路径
        model_path = QFileDialog.getOpenFileName(filter="*.pt")
        #只有选择了模型文件，model_path[0]才有值
        if model_path[0]:
            path = model_path[0]
            print(path)
            #将path赋值给model成员
            self.model = torch.hub.load("./","custom",path=path,source="local")

    #7.视频选择函数
    def video_choose(self):
        print("视频检测")
        #获取视频路径
        #指定开始文件开始路径
        path = QFileDialog.getOpenFileName(dir="./video",filter="*.mp4")
        if path[0]:
            video_path = path[0]
            #将所选视频路径传参，使视频成功获取
            self.video = cv2.VideoCapture(video_path)
            self.video_timer.start()
    
    #8.视频图像显示与检测
    def video_image_display(self):
        #print("视频图像显示")
        #使用read函数读取视频
        ret,frame = self.video.read()
        #如果视频播放完毕，ret为假，应该清空显示界面并关闭定时器
        if not ret:
            self.label_video.clear()
            self.label_video_detect.clear()
            self.video_timer.stop()
        else:
            frame = cv2.cvtColor(frame,cv2.COLOR_BGR2RGB)
            #矩阵转qmiage
            video_qimage = convert2QImage(frame)    
            #qimage转qpixmap
            video_qpixmap = QPixmap.fromImage(video_qimage)
            #将视频图像显示在指定位置
            self.label_video.setPixmap(video_qpixmap)
            #检测视频图像
            self.detect_image(frame,self.label_video_detect)

    #9.视频获取函数
    #输入b站视频网址进行视频获取
    def get_bilibili_video(self):
        url = self.lineEdit_url.text()
        #直接调用文件中函数先写函数名
        video_info = pc_video.get_video_info(url)
        pc_video.save_video(video_info)
        #视频生成后，清空lineEdit
        #创建一个弹窗的对象
        box = QMessageBox()
        #可以修改弹窗标题
        box.setWindowTitle("消息")
        box.setBaseSize(200,150)
        box.setText('视频已保存')
        box.exec()
        self.lineEdit_url.clear()

    #10.获取检测结果的文本信息并且进行切分
    def plot_detect_information(self,result):
        #获取检测结果表格形式
        detect_sum = result.pandas().xywh[0]
        #列索引name这列
        obj_sum = detect_sum["name"]
        #进一步提取列信息，对检测目标计数归类
        obj_value = obj_sum.value_counts()
        #提取准确的检测目标信息以及其数量
        size = len(obj_value)
        for i in range(size):
            obj = obj_value.index[i]
            obj_num = obj_value[i]
            data = obj + "的数量是" + str(obj_num)
            print(data)


if __name__ == "__main__":
    app = QApplication(sys.argv)

    window = MainWindow()
    window.show()
    
    app.exec()