import os, sys

from os.path import dirname, join, abspath
sys.path.insert(0, abspath(join(dirname(__file__), '..')))

from flask import request, render_template, url_for, redirect, session, make_response, jsonify
from flask_session import Session
from flask_mail import Message, Mail
from datetime import timedelta
import io, jwt, time, json
from base64 import encodebytes
import base64
from PIL import Image

from myapp.Model.Admin import *
from myapp.Model.HSSVGV import * 
from myapp.Controller.StatusCode import Response
from myapp.init import app, path_root, mail

class CLoginForm():
    instance = None

    limit_for_authentication = [
        'all_users',
        'add_user',
        'update_user',
        'delete_user'
    ]

    #Singleton
    def Instance():
        if CLoginForm.instance is None:
            CLoginForm.instance = CLoginForm()

        return CLoginForm.instance

    def get_response_image(self, image_path):
        with open(image_path, "rb") as img_file:
            my_string = base64.b64encode(img_file.read())

        return my_string.decode('ascii')

    def CheckImage(self, image):
        if image == None or (not os.path.exists(image)):
            return self.get_response_image(path_root + r'\Hinh3x4\default.jpg') 

        return 'data:image/jpeg;base64,' + self.get_response_image(image)

    def login_UserType(self, username, password):
        if Admin.Instance().Login(username, password):
            return 0

        if HSSV.Instance().Login(username, password):
            return 1

        if GiaoVien.Instance().Login(username, password):
            return 2

        if GiaoVu.Instance().Login(username, password):
            return 3

        return None

    def CheckUserName(self, username):
        if HSSV.Instance().Login_GetUserName(username):
            return True
        
        if Admin.Instance().Login_GetUserName(username):
            return True

        if GiaoVien.Instance().Login_GetUserName(username):
            return True
        
        if GiaoVu.Instance().Login_GetUserName(username):
            return True

        return False

    def send_email(self, subject, sender, recipients, text_body, html_body):
        token = self.get_reset_password_token
        msg = Message(subject, sender = sender, recipients = [recipients])
        msg.body = text_body
        html_body = render_template(path_root + r'\ForgotPassHTML\htmlbody.html' , password = "123456789")
        msg.html = html_body
        mail.send(msg)

    def get_reset_password_token(self, username, expires_in = 600):
        info = {
            'reset_password': username,
            'exp': time.time() + expires_in
        }
        
        return jwt.encode(info, app.config['SECRET_KEY'], algorithm = "H256").decode('utf-8')

    def verify_reset_password_token(self, token):
        try:
            id = jwt.decode(token, app.config['SECRET_KEY'], algorithm = "H256")['reset_password']
        except:
            return None
        return id

    def send_password_reset_email(self, username, mail):
        token = get_reset_password_token(username)
        send_email('[ICH] Reset Your Password', sender = app.config['ADMINS'][0], recipients = [mail],
                text_body = render_template('email/reset_password.txt', user = username, token = token),
                html_body = render_template('email/reset_password.html', user = username, token = token))

    def CheckEmail(self, email):
        if HSSV.Instance().CheckEmail(email):
            return True

        if GiaoVu.Instance().CheckEmail(email):
            return True

        if GiaoVien.Instance().CheckEmail(email):
            return True

        if Admin.Instance().CheckEmail(email):
            return True

        return False

limit_for_authentication = [
  'camera',
  'del',
  'giolamviec',
  'hssv', 
  'hs',
  'put',
  'uploadimages',
  'thongtin',
  'excel',
  'ft', 
  'tktt',
  'tk'
]

@app.before_request
def before_request():
    session.permanent = True
    app.permanent_session_lifetime = timedelta(minutes=10)

    # if 'loggedIn' not in session and request.endpoint in limit_for_authentication:
    #     response = Response()    
    #     response.create(Response.NOT_AUTHENTICATION)
    #     return jsonify(json.dumps(response.__dict__))
    
@app.route('/api/login', methods = ['POST'])
def login():
    if request.method == 'POST':
        try:
            response = Response()
            params = request.get_json()

            if 'loggedIn' in session:
                session.pop('loggedIn', None) 
            
            if 'username' in session:
                session.pop('username', None) 
            
            if 'password' in session:
                session.pop('password', None) 
            
            Username = params['username']
            Password = params['password']
            
            #check username có tồn tại hay ko
            if not CLoginForm.Instance().CheckUserName(Username):
                response.create(Response.UNAUTHORIZED) 
            else:
                #biến status dùng để kt loại người dùng 
                status = CLoginForm.Instance().login_UserType(Username, Password)

                if status != None:
                    #lưu infor
                    session['loggedIn'] = True
                    session['username'] = Username
                    session['password'] = Password

                    response.create(Response.SUCCESS)
                    response.status =  status
                else:
                    response.create(Response.FORBIDDEN)    

        except(ValueError, KeyError, TypeError) as error:
            print(error)    
            response.create(Response.NOT_FOUND)
            response.message = "Lỗi: Không thể đăng nhập"           
        
        finally: 
            return jsonify(json.dumps(response.__dict__))

@app.route('/api/logout')
def Logout():
    response = Response()
    try:
        if 'loggedIn' in session:
            session.pop('loggedIn', None)

        if 'username' in session:
            session.pop('username', None) 
            
        if 'password' in session:
            session.pop('password', None) 

        response.create(Response.SUCCESS)
        
    except(ValueError, KeyError, TypeError) as error:
        print (error)
        response.create(Response.NOT_FOUND)
        response.message = "Lỗi: Không thể đăng xuất"
    
    finally:
        return jsonify(json.dumps(response.__dict__))

# @app.route('/api/forgot', methods = ['POST'])
# def forgot():
#     if request.method == 'POST':
#         response = Response()
#         params = request.get_json()  

#         #check email có tồn tại hay ko
#         if not CLoginForm.Instance().CheckUserName(params['email']):
#             response.create(Response.UNAUTHORIZED) 
#         else:
#             CLoginForm.Instance().send_email("Forgot Password",
#                         sender = app.config['MAIL_SERVER'], recipients = params['email'],
#                         text_body = render_template('email/reset_password.txt'),
#                         html_body = render_template('email/reset_password.html'))
        
#         return jsonify(json.dumps(response.__dict__))

# @app.route('/api/comfirm', methods = ['GET'])
# def Confirm():
#     if request.method == 'GET':
#         response = Response()
#         params = request.get_json()  

#         if CLoginForm.Instance().verify_reset_password_token(params['token']) is not None:
#             #send form để nhập pass

#             redirect("")
#             print("abc")
#         else: #token hết hạn
#             print("abc")
            
#         return jsonify(json.dumps(response.__dict__))

@app.route('/api/forgot', methods = ['POST'])
def forgot():
    if request.method == 'POST':
        response = Response()
        params = request.get_json()  

        #check email có tồn tại hay ko
        if not CLoginForm.Instance().CheckEmail(params['email']):
            response.create(Response.UNAUTHORIZED) 
        else:
            CLoginForm.Instance().send_email("Forgot Password",
                        sender = app.config['MAIL_SERVER'], recipients = params['email'],
                        text_body = "Hello",
                        html_body = "ac")
        
        return jsonify(json.dumps(response.__dict__))
