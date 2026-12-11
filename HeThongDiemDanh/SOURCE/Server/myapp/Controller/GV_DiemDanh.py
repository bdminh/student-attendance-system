import os, sys

from os.path import dirname, join, abspath
sys.path.insert(0, abspath(join(dirname(__file__), '..')))

from flask import flash, request, session, jsonify
from werkzeug.utils import secure_filename
from flask_session import Session

import math
import warnings
import numpy as np
warnings.filterwarnings("ignore")

import json
import cv2, time
import base64
import matplotlib.pyplot as plt
import threading
from imutils.video import FPS
from imutils.video import VideoStream

from myapp.Controller.StatusCode import Response

from myapp.Model.DSDiemDanh import DSDD
from myapp.Model.TimeWork import TimeWork
from myapp.Model.HSSVGV import HSSV, GiaoVien
from myapp.Model.TimeSubject import TimeSubject

from myapp.setup.st_FPS import CFPS
from myapp.setup.st_resolution import Resolution
from myapp.setup.yolov3 import yolo
from myapp.init import app, path_root

class CDiemDanh(threading.Thread):
    def __init__(self, idcamera, username, password, ip, idtimework, idgv, date, idtime, time):
        threading.Thread.__init__(self)
        self.idcamera = idcamera
        self.username = username
        self.password = password 
        self.ip = ip
        self.idtimework = idtimework
        self.idgv = idgv
        self.date = date
        self.idtime = idtime
        self.time = time

    def ConvertTime(self, Time):
        hours, minutes, seconds = (str(i) for i in Time.split(':'))
        return f"{hours}-{minutes}"

    def get_response_image(self, image_path):
        with open(image_path, "rb") as img_file:
            my_string = base64.b64encode(img_file.read())

        return my_string.decode('ascii')

    def SaveHSKhongCoMat(self):
        tw = TimeWork.Instance().GV_GetByID(self.idtimework)
        DSHocSinhChuaDiemDanh = DSDD.Instance().DSHocSinhChuaDiemDanh(self.idtimework, tw[7])

        if DSHocSinhChuaDiemDanh is not None:
            for hs in DSHocSinhChuaDiemDanh:
                msg = DSDD.Instance().InsertHocSinh_DD(hs[0], self.idtimework, self.idgv, 'v', None, None)

    def CheckImageHinh3x4(self, image): #hình 3x4 chỉ lưu tên hình
        if image == None or (not os.path.exists(image)):
            return self.get_response_image(path_root + r'\Hinh3x4\default.jpg') 

        return self.get_response_image(image)

    def CheckImageDiemDanh(self, image):
        #hình điểm danh lưu path
        if image == None or (not os.path.exists(image)):
            return self.get_response_image(path_root + r'\DiemDanh\default.jpg') 

        return self.get_response_image(image) 

    #ConvertToJson_1 va ConvertToJson_2 dung de luu db cho nguoi dung chinh sua
    #cho danh sách có id
    def ConvertToJson_1(self, res, data, malop):
        if data is not None:
            for record in data:
                MaSo = record[0]
                HoVaChuLot = record[1]
                Ten = record[2]
                TrangThai = record[3]
                GVNhanXet = record[4]
                NhanXetCuaGV = record[5]
                image0 = self.CheckImageHinh3x4(record[7])
                image1 = self.CheckImageDiemDanh(record[6])

                temp = {
                    'malop': malop,
                    'maso': MaSo,    
                    'lastname': HoVaChuLot,
                    'name': Ten,
                    'status': TrangThai,
                    'gv': GVNhanXet,
                    'nhanxet': NhanXetCuaGV,
                    'image0': image0,
                    'image1': image1 
                }

                res.append(temp)

    #cho danh sách unknown
    def ConvertToJson_2(self, res, data, malop):
        if data is not None:
            for record in data:
                MaSo = record[0]
                HoVaChuLot = ""
                Ten = ""
                TrangThai = record[1]
                GVNhanXet = record[2]
                NhanXetCuaGV = record[3]
                image0 = self.CheckImageHinh3x4(None) #học sinh unknown không có ảnh 3x4 nên để None
                image1 = self.CheckImageDiemDanh(record[4])

                temp = {
                    'malop': malop,
                    'maso': MaSo,    
                    'lastname': HoVaChuLot,
                    'name': Ten,
                    'status': TrangThai,
                    'gv': GVNhanXet,
                    'nhanxet': NhanXetCuaGV,
                    'image0': image0,
                    'image1': image1
                }
                    
                res.append(temp)

    def SaveRootJson(self):
        tw = TimeWork.Instance().GV_GetByID(self.idtimework)
        
        MaLop = tw[7]
        
        DSHS = DSDD.Instance().GV_GetDanhSachDiemDanhTheoTiet(self.idtimework, MaLop, self.date, self.idtime)
        DSHSUnknown = DSDD.Instance().GV_GetDanhSachDiemDanhTheoTietUnknown(self.idtimework, MaLop, self.date, self.idtime)
        res = [] #insert to db

        if DSHS is not None:
            self.ConvertToJson_1(res, DSHS, MaLop)

        if DSHSUnknown is not None:
            self.ConvertToJson_2(res, DSHSUnknown, MaLop)

        #save bản gốc
        temp = TimeSubject.Instance().GetByID(self.idtime)
        ThoiDiem = self.ConvertTime(temp[2]) #chuyen : sang - de tranh bi loi ten thu muc
            
        if not os.path.exists(path_root + r'\DiemDanh\{}-{}-{}.json'.format(self.date, ThoiDiem, MaLop)):    
            #Write the object to file.
            with open(path_root + r'\DiemDanh\{}-{}-{}.json'.format(self.date, ThoiDiem, MaLop), 'w', encoding = 'utf8') as jsonFile:
                json.dump(res, jsonFile, sort_keys = True, indent = 4, ensure_ascii = False)

    def run(self):
        fps = CFPS.Instance().start()

        connection = f"rtsp://{self.username}:{self.password}@{self.ip}/h264_stream"
        cap = VideoStream(connection, resolution = Resolution.p720.value).start()
        #cap = VideoStream(src = 0, resolution = Resolution.p720.value).start()
        
        TimeWork.Instance().GV_UpdateStatus(self.idtimework)
        
        start_time = time.time()

        tw = TimeWork.Instance().GV_GetByID(self.idtimework)
        while True:
            try:
                frame = cap.read()

                if frame is None:
                    pass

                output = yolo.Instance().DiemDanh(frame, self.idcamera, self.idtimework, self.idgv, self.date, self.time, tw[7])

                # Show the frame
                cv2.imshow(str(self.idtimework), output)
                
                fps.update()
                cv2.waitKey(10)

                if cv2.waitKey(1) & 0xFF == ord('q'):
                    fps.stop()
                    self.SaveHSKhongCoMat()
                    self.SaveRootJson()
                    cap.stop()
                    break

            except Exception as error:
                print(error)
                pass
            
            finally:
                elapsed_time = time.time() - start_time
                
                if int(elapsed_time) > 600:
                    fps.stop()
                    self.SaveHSKhongCoMat()
                    self.SaveRootJson()
                    cap.stop()
                    break

class GVDiemDanh():
    instance = None

    #Singleton
    def Instance():
        if GVDiemDanh.instance is None:
            GVDiemDanh.instance = GVDiemDanh()

        return GVDiemDanh.instance

    def ConvertTime(self, Time):
        hours, minutes, seconds = (str(i) for i in Time.split(':'))
        return f"{hours}-{minutes}"

    def get_response_image(self, image_path):
        with open(image_path, "rb") as img_file:
            my_string = base64.b64encode(img_file.read())

        return 'data:image/jpeg;base64,' + my_string.decode('ascii')

    def SaveHSKhongCoMat(self):
        DSHocSinhChuaDiemDanh = DSDD.Instance().DSHocSinhChuaDiemDanh(self.idtimework)

        if DSHocSinhChuaDiemDanh is not None:
            for hs in DSHocSinhChuaDiemDanh:
                msg = DSDD.Instance().InsertHocSinh_DD(hs[0], self.idtimework, 'v', None, None)

    def CheckImageHinh3x4(self, image): #hình 3x4 chỉ lưu tên hình
        if image == None or (not os.path.exists(image)):
            return self.get_response_image(path_root + r'\Hinh3x4\default.jpg') 

        return self.get_response_image(image)

    def CheckImageDiemDanh(self, image):
        #hình điểm danh lưu path
        if image == None or (not os.path.exists(image)):
            return self.get_response_image(path_root + r'\DiemDanh\default.jpg') 

        return self.get_response_image(image) 

    #ConvertToJson_1 va ConvertToJson_2 dung de luu db cho nguoi dung chinh sua
    #cho danh sách có id
    def ConvertToJson_1(self, res, data, malop):
        if data is not None:
            for record in data:
                MaSo = record[0]
                HoVaChuLot = record[1]
                Ten = record[2]
                TrangThai = record[3]
                GVNhanXet = record[4]
                NhanXetCuaGV = record[5]
                image0 = self.CheckImageHinh3x4(record[7])
                image1 = self.CheckImageDiemDanh(record[6])

                temp = {
                    'malop': malop,
                    'maso': MaSo,    
                    'lastname': HoVaChuLot,
                    'name': Ten,
                    'status': TrangThai,
                    'gv': GVNhanXet,
                    'nhanxet': NhanXetCuaGV,
                    'image0': image0,
                    'image1': image1 
                }

                res.append(temp)

    #cho danh sách unknown
    def ConvertToJson_2(self, res, data, malop):
        if data is not None:
            for record in data:
                MaSo = record[0]
                HoVaChuLot = ""
                Ten = ""
                TrangThai = record[1]
                GVNhanXet = record[2]
                NhanXetCuaGV = record[3]
                image0 = self.CheckImageHinh3x4(None) #học sinh unknown không có ảnh 3x4 nên để None
                image1 = self.CheckImageDiemDanh(record[4])

                temp = {
                    'malop': malop,
                    'maso': MaSo,    
                    'lastname': HoVaChuLot,
                    'name': Ten,
                    'status': TrangThai,
                    'gv': GVNhanXet,
                    'nhanxet': NhanXetCuaGV,
                    'image0': image0,
                    'image1': image1
                }
                    
                res.append(temp)

    def DiemDanh(self):
        try:
            response = Response()

            MaLop = request.args.get('malop')
            Date = request.args.get('date') #Ngày -- yyyy-MM-dd
            IDTime = request.args.get('idtime') #Giờ
            Username = request.args.get('username')

            data = TimeWork.Instance().GV_GetIDGLV(Date, IDTime, MaLop)
            IDTimeWork = data[0]
            IDCamera = data[1]
            c_Username = data[2]
            c_Password = data[3]
            IP = data[4]
            Status = data[5]
            Time = data[6]

            user = GiaoVien.Instance().GetByUsername(Username)

            if user is None:
                response.create(Response.NOT_FOUND)
                response.message = "Lỗi: User không tồn tại"
                return jsonify(json.dumps(response.__dict__))

            if Status == 0:
                TimeWork.Instance().GV_UpdateStatus(IDTimeWork)
                thread = CDiemDanh(IDCamera, c_Username, c_Password, IP, IDTimeWork, user[0], Date, IDTime, Time)
                thread.start()

                response.create(Response.SUCCESS)
                response.message = "Thông báo: điểm danh thành công, nhấn lại để xem kết quả"
                return jsonify(json.dumps(response.__dict__))

            #IDHSSV, HoVaChuLot, Ten, TrangThai, GVNhanXet, NhanXetCuaGV
            DSHS = DSDD.Instance().GV_GetDanhSachDiemDanhTheoTiet(IDTimeWork, MaLop, Date, IDTime)
            DSHSUnknown = DSDD.Instance().GV_GetDanhSachDiemDanhTheoTietUnknown(IDTimeWork, MaLop, Date, IDTime)
            res = [] #insert to db

            if DSHS is not None:
                self.ConvertToJson_1(res, DSHS, MaLop)

            if DSHSUnknown is not None:
                self.ConvertToJson_2(res, DSHSUnknown, MaLop)

            response.create(Response.SUCCESS)
            response.data = res

        except Exception as error:
            print(error)
            response.create(Response.NOT_FOUND)
            response.message = "Lỗi: Không thể điểm danh"

        finally:
            return jsonify(json.dumps(response.__dict__))

    def PUTDanhSachDiemDanh(self):
        try:
            response = Response()
            data = request.get_json()

            MaLop = data['malop']
            MaSo = data['maso']                    
            Date = data['date']
            Time = data['time']
            Status = data['status']
            NhanXet = data['nhanxet']
            
            IDHSSV = HSSV.Instance().GetByMaLopMaSo(MaLop, MaSo)
            IDTimeWork = TimeWork.Instance().GV_GetIDGLV(Date, Time, MaLop)[0]
            
            status = DSDD.Instance().GV_UpdateDanhSachDiemDanh(IDHSSV, IDTimeWork, Status, NhanXet)

            response.create(Response.SUCCESS)
            response.message = status
        
        except Exception as error:
            print (error)
            response.create(Response.NOT_FOUND)
            response.data = "Lỗi: Không thể cập nhập học sinh"

        finally:
            return jsonify(json.dumps(response.__dict__))

@app.route("/api/gv-dd", methods = ["GET"])
def GV_DiemDanh():
    if request.method == "GET":
        return GVDiemDanh.Instance().DiemDanh()

@app.route('/api/gv-tk', methods= ['PUT'])
def GV_UpdateNhanXet():
    if request.method == 'PUT':
        return GVDiemDanh.Instance().PUTDanhSachDiemDanh()


