import os
from os.path import dirname 
from os.path import join
from os.path import abspath

import sys
sys.path.insert(0, abspath(join(dirname(__file__), '..')))

from flask import flash
from flask import request
from flask import jsonify

import json

from myapp.Controller.StatusCode import Response
from myapp.Model.HSSVGV import HSSV
from myapp.Model.Camera import Camera
from myapp.init import app, path_root

class CGV_HS():
    instance = None

    # Singleton
    def Instance():
        if CGV_HS.instance is None:
            CGV_HS.instance = CGV_HS()

        return CGV_HS.instance

    def GetDanhSachHocSinh(self, malop):
        try:
            response = Response()
            data = HSSV.Instance().GV_GetList(malop)

            res = []
            if data is not None:
                # data là -1 (lỗi db) or None (mảng rỗng) -> lỗi
                for record in data:
                    IDHSSV = record[0]
                    MaLop = record[1]
                    MaSo = record[2]
                    Lastname = record[3]
                    Name = record[4]
                    Dateofbirth = record[5]
                    Email = record[6]
                    Phone = record[7]

                    temp = {
                        "idhssv": IDHSSV,
                        "malop": MaLop,
                        'maso': MaSo,
                        'lastname': Lastname,
                        'name': Name,
                        'dateofbirth': Dateofbirth,
                        'phone': Phone,
                        'email': Email
                    }
                    res.append(temp)

            response.create(Response.SUCCESS)
            response.data = res

        except(ValueError, KeyError, TypeError) as error:
            response.create(Response.NOT_FOUND)
            response.message = "Lỗi: Không thể lấy danh sách học sinh"

        finally:
            return jsonify(json.dumps(response.__dict__))

    def Insert(self):
        try:
            response = Response()
            data = request.get_json()

            MaLop = data['malop']
            MaSo = data['maso']
            Lastname = data['lastname']
            Name = data['name']
            Dateofbirth = data['dateofbirth']
            Phone = data['phone']
            Email = data['email']

            if HSSV.Instance().GV_Check(MaLop, MaSo):
                response.create(Response.NOT_FOUND)
                response.message = "Trùng mã số"
            else:
                status = HSSV.Instance().GV_Insert(MaLop, MaSo, Lastname, Name, Dateofbirth, Phone, Email)
                response.create(Response.SUCCESS)
                response.message = status

        except(ValueError, KeyError, TypeError) as error:
            print(error)
            response.create(Response.NOT_FOUND)
            response.message = "Lỗi: Không thể thêm học sinh"

        finally:
            return jsonify(json.dumps(response.__dict__))

    def Put(self):
        try:
            response = Response()
            data = request.get_json()

            IDHSSV = data['idhssv']
            MaLop = data['malop']
            MaSo = data['maso']
            Lastname = data['lastname']
            Name = data['name']
            Dateofbirth = data['dateofbirth']
            Phone = data['phone']
            Email = data['email']

            if HSSV.Instance().GV_Check_Update(IDHSSV, MaLop, MaSo):
                status = HSSV.Instance().GV_Update(IDHSSV, MaLop, MaSo, Lastname, Name, Dateofbirth, Phone, Email)
                response.create(Response.SUCCESS)
                response.message = status
            else:
                if HSSV.Instance().GV_Check(MaLop, MaSo):
                    response.create(Response.NOT_FOUND)
                    response.message = "Trùng mã số"
                else:
                    status = HSSV.Instance().GV_Update(IDHSSV, MaLop, MaSo, Lastname, Name, Dateofbirth, Phone, Email)
                    response.create(Response.SUCCESS)
                    response.message = status

        except Exception as error:
            print(error)
            response.create(Response.NOT_FOUND)
            response.message = "Không thể cập nhập học sinh"
            
        finally:
            return jsonify(json.dumps(response.__dict__))

    def Delete(self):
        try:
            response = Response()
            data = request.get_json()
            IDHSSV = data["idhssv"]
            status = HSSV.Instance().GV_DeActive(IDHSSV)
            response.create(Response.SUCCESS)
            response.message = status

        except(ValueError, KeyError, TypeError) as error:
            response.create(Response.NOT_FOUND)
            response.message = "Không thể xóa học sinh"
            
        finally:
            return jsonify(json.dumps(response.__dict__))

    def GV_GetDSLop(self):
        try:
            response = Response()
            data = HSSV.Instance().GV_GetListClass()

            res = []
            if data is not None:
                # data là -1 (lỗi db) or None (mảng rỗng) -> lỗi
                for record in data:
                    MaLop = record[0]

                    temp = {
                        "malop": MaLop
                    }
                    res.append(temp)

                response.create(Response.SUCCESS)
                response.data = res

        except(ValueError, KeyError, TypeError) as error:
            response.create(Response.NOT_FOUND)
            response.message = "Lỗi: Không thể lấy danh sách lớp"

        finally:
            return jsonify(json.dumps(response.__dict__))

@app.route('/api/gv-hssv', methods = ['GET'])
def GV_GetDanhSachHocSinh():
    if request.method == 'GET':
        lop = request.args.get('lop')
        return CGV_HS.Instance().GetDanhSachHocSinh(lop)

@app.route('/api/gv-hssv', methods = ['POST'])
def GV_PostHocSinh():
    if request.method == 'POST':
        return CGV_HS.Instance().Insert()

@app.route('/api/gv-hssv', methods = ['PUT'])
def GV_PutHocSinh():
    if request.method == 'PUT':
        return CGV_HS.Instance().Put()

@app.route('/api/gv-hssv-del', methods = ['POST'])
def GV_DeleteHocSinh():
    if request.method == 'POST':
        return CGV_HS.Instance().Delete()

@app.route('/api/gv-dslop', methods=['GET'])
def GV_GetDSLop():
    if request.method == 'GET':
        return CGV_HS.Instance().GV_GetDSLop()


