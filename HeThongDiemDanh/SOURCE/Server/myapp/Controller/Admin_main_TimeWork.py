import os
from os.path import dirname
from os.path import join
from os.path import abspath

import sys
sys.path.insert(0, abspath(join(dirname(__file__), "..")))

from flask import request
from flask import jsonify
import json
import cv2

from myapp.Controller.StatusCode import Response
from myapp.Model.TimeWork import *
from myapp.Model.TimeSubject import *
from myapp.Model.Camera import *
from myapp.Model.Subject import *
from myapp.init import app

class CTimeWork():
    instance = None

    #Singleton
    def Instance():
        if CTimeWork.instance is None:
            CTimeWork.instance = CTimeWork()

        return CTimeWork.instance

    def GetList(self):
        try:
            response = Response()
            data = TimeWork.Instance().Admin_GetList()

            res = []
            if data is not None:
                for record in data: #data là -1 (lỗi db) or None (mảng rỗng) -> lỗi 
                    IDTimeWork = record[0]
                    IDCamera = record[1]
                    Time = record[2]
                    Date = record[3]
                    Room = record[4]
                    MaLop = record[5]
                    Subject = record[6]

                    temp = {
                        "idtimework": IDTimeWork,
                        "idcamera": IDCamera,
                        "time": Time,
                        "date": Date,
                        "room": Room,
                        "malop": MaLop,
                        "subject": Subject
                    }
                    res.append(temp)

            response.create(Response.SUCCESS)
            response.data = res
        
        except(ValueError, KeyError, TypeError) as error:
            response.create(Response.NOT_FOUND)
            response.message = "Không thể lấy danh sách giờ làm việc"

        finally:
            return jsonify(json.dumps(response.__dict__))

    def Swaps(self, a, b): #IDGioFrom IDGioTo 
        if a < b:
            return a, b
        
        return b, a

    def PostMuilti(self):
        try:
            response = Response()
            data = request.get_json()

            res = []
            
            IDCamera = data["idcamera"]
            Date = data["date"]
            IDTimeFrom = data["idtimefrom"]
            IDTimeTo = data["idtimeto"]
            MaLop = data["malop"]
                
            for i in range(IDTimeFrom, IDTimeTo + 1):
                if not TimeWork.Instance().Admin_Check(IDCamera, MaLop, Date, i):
                    status = TimeWork.Instance().Admin_Insert(IDCamera, Date, i, MaLop)

                    temp = {
                        "idcamera": IDCamera,
                        "date": Date,
                        "idtimefrom": IDTimeFrom,
                        "idtimeto": IDTimeTo,
                        "malop": MaLop,
                        "status": status
                    }
                    res.append(temp)

            response.create(Response.SUCCESS)
            response.data = res
        
        except Exception as error:
            print(error)
            response.create(Response.NOT_FOUND)
            response.message = "Không thể tạo giờ làm việc"

        finally:
            return jsonify(json.dumps(response.__dict__))

    def Put(self):
        try:
            response = Response()
            data = request.get_json()
            
            IDTimeWork = data['idtimework']
            IDCamera = data["idcamera"]
            Date = data["date"]
            IDTime = data["idtime"]
            MaLop = data["malop"]
            IDSubject = data["idsubject"]

            if TimeWork.Instance().Admin_Check_Update(IDTimeWork, IDCamera, MaLop, Date, IDTime):
                status = TimeWork.Instance().Admin_Update(IDTimeWork, IDCamera, Date, IDTime, MaLop, IDSubject)
                response.create(Response.SUCCESS)
                response.message = status
            else:
                if TimeWork.Instance().Admin_Check(IDCamera, MaLop, Date, IDTime):
                    response.create(Response.NOT_FOUND)
                    response.message = "Trùng giờ điểm danh"
                else:
                    status = TimeWork.Instance().Admin_Update(IDTimeWork, IDCamera, Date, IDTime, MaLop, IDSubject)
                    response.create(Response.SUCCESS)
                    response.message = status
        
        except(ValueError, KeyError, TypeError) as error:
            response.create(Response.NOT_FOUND)
            response.message = "Không thể cập nhập giờ làm việc"

        finally:
            return jsonify(json.dumps(response.__dict__))

    def Delete(self):
        try:
            response = Response()
            data = request.get_json()
            IDTimeWork = data["idtimework"]
            status = TimeWork.Instance().Admin_DeActive(IDTimeWork)

            response.create(Response.SUCCESS)
            response.message = status

        except(ValueError, KeyError, TypeError) as error:
            response.create(Response.NOT_FOUND)
            response.message = "Không thể xóa giờ làm việc"
            
        finally:
            return jsonify(json.dumps(response.__dict__))

    def GetListTimeSubject(self):
        try:
            response = Response()
            data = TimeSubject.Instance().GetListTimeSubject()
            res = []

            if data is not None: 
                for record in data:
                    temp = {
                        "idtimesubject": record[0], 
                        "name": record[1],
                        "time": record[2]
                    }

                    res.append(temp)

            response.create(Response.SUCCESS)
            response.data = res

        except(ValueError, KeyError, TypeError) as error:
            response.create(Response.NOT_FOUND)
            response.message = "Không thể lấy danh sách tiết học"
            
        finally:
            return jsonify(json.dumps(response.__dict__))

    def GetListSubject(self):
        try:
            response = Response()
            res = []

            data = Subject.Instance().Admin_GetListSubject()
            
            if data is not None: 
                for record in data:
                    temp = {
                        "idsubject": record[0], 
                        "name": record[1]
                    }

                    res.append(temp)

            response.create(Response.SUCCESS)
            response.data = res

        except(ValueError, KeyError, TypeError) as error:
            response.create(Response.NOT_FOUND)
            response.message = "Không thể lấy danh sách môn học"
            
        finally:
            return jsonify(json.dumps(response.__dict__))

# GioLamViec
@app.route("/api/admin-timework", methods = ["GET"])
def Admin_GetList():
    if request.method == "GET":
        return CTimeWork.Instance().GetList()

@app.route("/api/admin-timework", methods = ["POST"])
def Admin_PostDanhSachGioLamViec():
    if request.method == "POST":
        return CTimeWork.Instance().PostMuilti()

@app.route("/api/admin-timework", methods = ["PUT"])
def Admin_PutDanhSachGioLamViec():
    if request.method == "PUT":
        return CTimeWork.Instance().Put()

@app.route("/api/admin-timework-del", methods = ["POST"])
def Admin_DeleteDanhSachGioLamViec():
    if request.method == "POST":
        return CTimeWork.Instance().Delete()

@app.route("/api/admin-timework-subject", methods = ["GET"])
def Admin_GetListSubject():
    if request.method == "GET":
        return CTimeWork.Instance().GetListSubject()

@app.route("/api/admin-timework-timesubject", methods = ["GET"])
def Admin_GetListMonHoc():
    if request.method == "GET":
        return CTimeWork.Instance().GetListTimeSubject()





