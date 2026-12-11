import os
from os.path import dirname
from os.path import join
from os.path import abspath

os.environ['KMP_DUPLICATE_LIB_OK'] = 'True'
os.environ["OPENCV_FFMPEG_CAPTURE_OPTIONS"] = "rtsp_transport;udp"

import sys
sys.path.insert(0, abspath(join(dirname(__file__), "..")))

import flask
from flask import request
from flask import jsonify
from flask import Response

import json
import cv2
import numpy as np

import imutils
from imutils.video import FPS
from imutils.video import VideoStream

from myapp.init import app
from myapp.Controller.StatusCode import Response
from myapp.Model.Camera import Camera
from myapp.Model.TimeWork import TimeWork

from myapp.setup.st_FPS import CFPS
from myapp.setup.st_resolution import Resolution
from myapp.setup.yolov3 import yolo

class CCamera():
    instance = None

    def __init__(self):
        self.offset = 10

    #Singleton
    def Instance():
        if CCamera.instance is None:
            CCamera.instance = CCamera()

        return CCamera.instance

    #Camera 
    def CheckConnection(self, username, password, ip):
        try:
            connection = "rtsp://{}:{}@{}/h264_stream".format(username, password, ip)
                
            cap = cv2.VideoCapture(connection)

            if cap is None or not cap.isOpened(): 
                return 0
            
            return 1

        except Exception as error:
            return 0

        finally:
            cap.release()

    def CheckCamera(self):
        try:
            response = Response()
            data = request.get_json()

            idcamera = data["idcamera"]
            Username = data['username']
            Password = data['password']
            ip = data["ip"]

            if not Camera.Instance().Admin_CheckID(idcamera):
                response.create(Response.NOT_FOUND)
                response.message = "Camera không tồn tại"
            else:
                Status = self.CheckConnection(Username, Password, ip)
                msg = Camera.Instance().Admin_UpdateStatus(Status, idcamera)
                response.create(Response.SUCCESS)    

        except Exception as error:
            response.create(Response.NOT_FOUND)
            response.message = "Không thể kiểm tra camera"

        finally:
            return jsonify(json.dumps(response.__dict__))

    # Camera
    def GetList(self):
        try:
            response = Response()
            data = Camera.Instance().Admin_GetList()

            res = []
            if data is not None:
                for record in data: #data là -1 (lỗi db) or None (mảng rỗng) -> lỗi 
                    IDCamera = record[0]
                    IP = record[1]
                    Username = record[2]
                    Password = record[3]
                    Room = record[4]
                    Status = record[5]
                    
                    temp = {
                        "idcamera": IDCamera,
                        "ip": IP,
                        "username": Username,
                        "password": Password,
                        "room": Room,
                        "status": Status
                    }
                    res.append(temp)

                response.create(Response.SUCCESS)
                response.data = res

        except Exception as error:
            response.create(Response.NOT_FOUND)
            response.message = "Không thể lấy danh sách camera"

        finally:
            return jsonify(json.dumps(response.__dict__))

    def Post(self):
        try:
            response = Response()
            data = request.get_json()

            IP = data["ip"]
            Room = data["room"]
            Username = data["username"]
            Password = data["password"]

            if Camera.Instance().Admin_CheckIP(IP):
                response.create(Response.ERROR)
                response.message = "Trùng IP"
            else:
                status = Camera.Instance().Admin_Insert(IP, Room, Username, Password)
                response.create(Response.SUCCESS)
                response.message = status

        except Exception as error:
            response.create(Response.NOT_FOUND)
            response.message = "Không thể tạo camera"

        finally:
            return jsonify(json.dumps(response.__dict__))

    def Put(self):
        try:
            response = Response()
            data = request.get_json()
            
            IDCamera = data["idcamera"]
            IP = data["ip"]
            Room = data["room"]
            Username = data["username"]
            Password = data["password"]

            if Camera.Instance().CheckIDCamera_Update(IDCamera, IP):
                status = Camera.Instance().Admin_Update(IDCamera, IP, Room, Username, Password)
                response.create(Response.SUCCESS)
                response.message = status
            else:
                if Camera.Instance().Admin_CheckIP(IP):
                    response.create(Response.NOT_FOUND)
                    response.message = "Trùng IP"
                else:
                    status = Camera.Instance().Admin_Update(IDCamera, IP, Room, Username, Password)
                    response.create(Response.SUCCESS)
                    response.message = status

        except Exception as error:
            response.create(Response.NOT_FOUND)
            response.message = "Không thể cập nhập camera"
            
        finally:
            return jsonify(json.dumps(response.__dict__))

    def Delete(self):
        try:
            response = Response()
            data = request.get_json()
            IDCamera = data["idcamera"]

            status = Camera.Instance().Admin_Deactive(IDCamera)
            status1 = TimeWork.Instance().Admin_Deactive_Camera(IDCamera)
            response.create(Response.SUCCESS)
            response.message = status

        except Exception as error:
            response.create(Response.NOT_FOUND)
            response.message = "Không thể xóa camera"
            
        finally:
            return jsonify(json.dumps(response.__dict__))

    def GetListID(self):
        try:
            response = Response()
            data = Camera.Instance().Admin_GetListID()

            res = []

            if data is not None:
                for record in data: #data là -1 (lỗi db) or None (mảng rỗng) -> lỗi 
                    IDCamera = record[0]

                    temp = {
                        "idcamera": IDCamera
                    }
                    res.append(temp)

                response.create(Response.SUCCESS)
                response.data = res

        except Exception as error:
            response.create(Response.NOT_FOUND)
            response.message = "Không thể lấy danh sách ID camera"

        finally:
            return jsonify(json.dumps(response.__dict__))

    def streaming(self, idcamera, ip, username, password):
        fps = CFPS.Instance().start()

        connection = f"rtsp://{username}:{password}@{ip}/h264_stream"
        cap = VideoStream(connection, resolution = Resolution.p720.value).start()
        #cap = VideoStream(src = 0, resolution = Resolution.p720.value).start()

        while True:
            try:
                frame = cap.read()

                if frame is None:
                    # stop the timer and display FPS information
                    CFPS.Instance().stop()
                    cap.stop()
                    break

                output = yolo.Instance().GetBoundingBox(frame, idcamera)

                flag, img = cv2.imencode('.jpg', output)

                if not flag:
                    continue

                img = img.tobytes()

                yield (b'--frame\r\n'
                       b'Content-Type: image/jpeg\r\n\r\n' + bytearray(img) + b'\r\n')
                
                fps.update()
                cv2.waitKey(10)

            except Exception as ex:
                print(ex)
                CFPS.Instance().stop()
                cap.stop()
                break

# Camera
@app.route("/api/admin-camera", methods = ["GET"])
def Camera_GetList():
    if request.method == "GET":
        return CCamera.Instance().GetList()

@app.route("/api/admin-camera", methods = ["POST"])
def Camera_Post():
    if request.method == "POST":
        return CCamera.Instance().Post()

@app.route("/api/admin-camera", methods = ["PUT"])
def Camera_Put():
    if request.method == "PUT":
        return CCamera.Instance().Put()

@app.route("/api/admin-camera-test", methods = ["POST"])
def Camera_PostStatusCamera():
    if request.method == "POST":
        return CCamera.Instance().CheckCamera()

@app.route("/api/admin-camera-del", methods = ["POST"])
def Camera_Delete():
    if request.method == "POST":
        return CCamera.Instance().Delete()

@app.route("/api/admin-camera-getlistid", methods = ["GET"])
def Camera_GetListID():
    if request.method == "GET":
        return CCamera.Instance().GetListID()

@app.route("/api/video_feed", methods = ["GET"])
def video_feed():
    if request.method == "GET":
        idcamera = request.args.get('idcamera')
        ip = request.args.get('ip')
        username = request.args.get('username')
        password = request.args.get('password')

        return flask.Response(CCamera.Instance().streaming(idcamera, ip, username, password), content_type = "multipart/x-mixed-replace; boundary=frame")


