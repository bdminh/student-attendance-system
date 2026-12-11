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
from myapp.Model.HSSVGV import*  
from myapp.init import app

class CTKHS():
    instance = None

    #Singleton
    def Instance():
        if CTKHS.instance is None:
            CTKHS.instance = CTKHS()

        return CTKHS.instance

    # Cap phat TK
    def GetListHSSV(self):
        try:
            response = Response()
            MaLop = request.args.get('malop')

            data = HSSV.Instance().Admin_GetList(MaLop)
            
            res = []
            if data is not None:
                for record in data: #data là -1 (lỗi db) or None (mảng rỗng) -> lỗi 
                    MaLop= record[0]
                    MaSo = record[1]
                    LastName = record[2]
                    Name = record[3]
                    Username = record[4]
                    Status = record[5]

                    temp = {
                        "malop": MaLop,
                        "maso": MaSo,
                        "lastname": LastName,
                        "name": Name,
                        "status": Status
                    }
                    res.append(temp)

            response.create(Response.SUCCESS)
            response.data = res
        
        except(ValueError, KeyError, TypeError) as error:
            response.create(Response.NOT_FOUND)
            response.message = "Không thể tạo danh sách học sinh"

        finally:    
            return jsonify(json.dumps(response.__dict__))
        
    def PutTaiKhoanHocSinh(self):
        try:
            response = Response()
            data = request.get_json()
            
            MaLop = data["malop"]
            MaSo = data["maso"]
            Username = data["username"]
            Password = data["password"]

            status = HSSV.Instance().Admin_Update(MaLop, MaSo, Username, Password)

            response.create(Response.SUCCESS)
            response.message = status
        
        except(ValueError, KeyError, TypeError) as error:
            response.create(Response.NOT_FOUND)
            response.message = "Không thể cập nhập tài khoản học sinh"

        finally:
            return jsonify(json.dumps(response.__dict__))

    def PutTaiKhoanHocSinh(self):
        try:
            response = Response()
            data = request.get_json()
            
            MaLop = data["malop"]
            MaSo = data["maso"]
            user = HSSV.Instance().Admin_GetListById(MaLop, MaSo)

            if user[11] == 0:
                Username = MaLop + MaSo
                Password = HSSV.Instance().Admin_ConvertNgaySinh(user[5])
                Password = HSSV.Instance().HashPassWord(Password)
                status = HSSV.Instance().Admin_Update(MaLop, MaSo, Username, Password)

            response.create(Response.SUCCESS)
            response.message = status
        
        except(ValueError, KeyError, TypeError) as error:
            response.create(Response.NOT_FOUND)
            response.message = "Không thể cập nhập tài khoản học sinh"

        finally:
            return jsonify(json.dumps(response.__dict__))

    def PutCapTaiKhoanTuDong(self):
        try:
            response = Response()
            ListStudent = HSSV.Instance().Admin_GetAll()
            
            for record in ListStudent:
                MaLop = record[1]
                MaSo = record[2]
                Username = record[9]
                Password = record[10]
                status = HSSV.Instance().Admin_CapTaiKhoanHS(MaLop, MaSo)

            response.create(Response.SUCCESS)
            response.message = status
        
        except(ValueError, KeyError, TypeError) as error:
            response.create(Response.NOT_FOUND)
            response.message = "Không thể tạo tài khoản tự động cho lớp"

        finally:
            return jsonify(json.dumps(response.__dict__))
    
# HSSV
@app.route("/api/admin-hssv", methods = ["GET"])
def Admin_GetListHSSV():
    if request.method == "GET":
        return CTKHS.Instance().GetListHSSV()

@app.route("/api/admin-hssv-hs", methods = ["PUT"])
def Admin_PutHocSinh():
    if request.method == "PUT":
        return CTKHS.Instance().PutTaiKhoanHocSinh()

@app.route("/api/admin-hssv-put", methods = ["GET"])
def Admin_PutCapTaiKhoan():
    if request.method == "GET":
        return CTKHS.Instance().PutCapTaiKhoanTuDong()


