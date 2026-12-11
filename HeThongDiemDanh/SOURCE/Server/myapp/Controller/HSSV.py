import os

from os.path import dirname
from os.path import join
from os.path import abspath

import sys
sys.path.insert(0, abspath(join(dirname(__file__), '..')))

from flask import flash
from flask import request
from flask import redirect
from flask import url_for
from flask import session
from flask import jsonify
from flask_session import Session

from werkzeug.utils import secure_filename
import cv2

import json
import base64
from base64 import encodebytes

from io import StringIO
from datetime import datetime

from myapp.Controller.StatusCode import Response
from myapp.init import app, path_root
from myapp.Model.HSSVGV import * 
from myapp.Model.ImagesUpload import *

from myapp.setup.mtcnn import FaceDetector

UPLOAD_FOLDER = path_root + '/HSSV_UpLoadImage'
ALLOWED_EXTENSIONS = {'txt', 'pdf', 'png', 'jpg', 'jpeg', 'gif', 'TXT', 'PDF', 'PNG', 'JPG', 'JPEG', 'GIF', 'xlsx', 'json'} #Phân biệt hoa thường
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONNTENT_LENGTH'] = 8 * 1024 * 1024

@app.errorhandler(OSError)
def handle_oserror(oserror):
    """ Flask framework hooks into this function is OSError not handled by routes """
    params = {'code': 500, 'message': StringIO(str(oserror)).getvalue()}
    response = Response()
    response.create(params)
    return jsonify(json.dumps(response.__dict__))

class CHSSV():
    instance = None

    #Singleton
    def Instance():
        if CHSSV.instance is None:
            CHSSV.instance = CHSSV()

        return CHSSV.instance

    def allowed_file(self, filename):
        return '.' in filename and \
            filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS   

    #Thong tin ca nhan
    def GetByUsername(self):
        try:
            response = Response()

            Username = request.args.get('username')
            
            data = HSSV.Instance().HSSV_Get(Username)
                
            res = []
            if data is not None:
                for record in data: #data là -1 (lỗi db) or None (mảng rỗng) -> lỗi 
                    MaLop = record[0]
                    MaSo = record[1]
                    LastName = record[2]
                    Name = record[3]
                    DateOfBirth = record[4]
                    Email = record[5]
                    Phone = record[6]

                    temp = {
                        'malop': MaLop,
                        'maso': MaSo,
                        'lastname': LastName,
                        'name': Name,
                        'dateofbirth': DateOfBirth,
                        'email': Email,
                        'phone': Phone   
                    }
                    res.append(temp)
            
            response.create(Response.SUCCESS)
            response.data = res
        
        except(ValueError, KeyError, TypeError) as error:
            response.create(Response.NOT_FOUND)
            response.message = "Không thể lấy thông tin học sinh"
        
        finally:
            return jsonify(json.dumps(response.__dict__))

    def get_response_image(self, image_path):
        with open(image_path, "rb") as img_file:
            my_string = base64.b64encode(img_file.read())

        return 'data:image/jpeg;base64,' + my_string.decode('ascii')

    def CheckImage(self, image):
        if image == None or (not os.path.exists(image)):
            return self.get_response_image(path_root + r'\Hinh3x4\default.jpg') 

        return self.get_response_image(image)

    def GetListImage(self):
        try:
            response = Response()
            Username = request.args.get('username')
            data = ImagesUpload.Instance().HSSV_GetListByUsername(Username)
                
            res = []
            if data is not None:
                for record in data: #data là -1 (lỗi db) or None (mảng rỗng) -> lỗi 
                    ID = record[0]
                    Path = record[1]
                    DateCreate = record[2]

                    temp = {
                        'id': ID,
                        'path': self.CheckImage(Path),
                        'datecreate': DateCreate
                    }
                    res.append(temp)

            response.create(Response.SUCCESS)
            response.data = res
        
        except(ValueError, KeyError, TypeError) as error:
            response.create(Response.NOT_FOUND)
            response.message = "Không thể lấy danh sách hình ảnh"
        
        finally:
            return jsonify(json.dumps(response.__dict__))

    def DeleteImage(self):
        try:
            response = Response()
            data = request.get_json()
            ID = data["id"]

            Image = ImagesUpload.Instance().HSSV_GetImageById(ID)
            status = ImagesUpload.Instance().HSSV_DeleteImage(ID)
            
            if os.path.exists(Image[2]):
                os.remove(Image[2])

            response.create(Response.SUCCESS)
            response.message = status
        
        except(ValueError, KeyError, TypeError) as error:
            response.create(Response.NOT_FOUND)
            response.message = "Không thể xóa hình ảnh"
        
        finally:
            return jsonify(json.dumps(response.__dict__))

    def UploadImages(self, file_element_name):
        response = Response()

        if request.method not in ['POST', 'PUT']:
            response.create(Response.NOT_FOUND)
            response.message = "Can only upload on POST/PUT methods"
            return jsonify(json.dumps(response.__dict__))

        try:
            request.files

        except OSError as e:
            print("ERROR ON INITIAL TOUCH OF request.files")
            response.create(Response.ERROR)
            response.message = "ERROR materializing files to disk: " + StringIO(str(e)).getvalue()
            return jsonify(json.dumps(response.__dict__))

        # must have <input type="file"> element
        if file_element_name not in request.files:
            response.create(Response.ERROR) 
            response.message = 'No files uploaded'
            return jsonify(json.dumps(response.__dict__))

        files = request.files.getlist(file_element_name)

        # if user did not select file, filename will be empty
        if len(files) == 1 and files[0].filename == '':
            response.create(Response.ERROR) 
            response.message = 'No selected file'
            return jsonify(json.dumps(response.__dict__))

        username = request.form['username']
        idhssv = HSSV.Instance().HSSV_GetID(username)

        # loop through uploaded files, saving
        for file in files:
            try:
                if file and self.allowed_file(file.filename):
                    filename = secure_filename(file.filename)
                    print("uploading file {} of type {}".format(filename, file.content_type))
                    temp_path = app.config['UPLOAD_FOLDER'] + r"\{}".format(username)
                    #status = ImagesUpload.Instance().HSSV_InsertImage(idhssv, os.path.join(temp_path, filename), datetime.today().strftime("%Y-%m-%d"))
                    
                    if not os.path.exists(temp_path):
                        os.mkdir(temp_path)

                    file.save(os.path.join(temp_path, filename))
                    image = cv2.imread(os.path.join(temp_path, filename))

                    FaceDetector.Instance().run(image, username, idhssv)
                    os.remove(os.path.join(temp_path, filename))
                else:
                    response.create(Response.ERROR) 
                    response.message = "định dạng file không hợp lệ " + filename
                    return jsonify(json.dumps(response.__dict__))

            except OSError as e:
                response.create(Response.ERROR) 
                response.message = "không thể lưu file " + filename + " to server: " + StringIO(str(e)).getvalue()
                return jsonify(json.dumps(response.__dict__))
                
        response.create(Response.SUCCESS)
        return jsonify(json.dumps(response.__dict__))

@app.route('/api/hssv-thongtin', methods = ['GET'])
def HSSV_GetByUsername():
    if request.method == 'GET':
        return CHSSV.Instance().GetByUsername()

@app.route('/api/hssv-image', methods=['GET'])
def HSSV_GetListImage():
    if request.method == 'GET':
        return CHSSV.Instance().GetListImage()

@app.route('/api/hssv-image-del', methods= ['POST'])
def HSSV_DeleteImage():
    if request.method == 'POST':
        return CHSSV.Instance().DeleteImage()

@app.route('/api/hssv-uploadimages',  methods = ["POST"])
def HSSV_UploadImages(file_element_name = "files[]"):
    return CHSSV.Instance().UploadImages(file_element_name)




