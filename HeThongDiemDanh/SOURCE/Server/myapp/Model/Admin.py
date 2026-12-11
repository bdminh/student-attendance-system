import os, sys

from os.path import dirname, join, abspath
sys.path.insert(0, abspath(join(dirname(__file__), '..')))

import hashlib 

from myapp.Model import Provider

class Admin():
    instance = None

    #Singleton
    def Instance():
        if Admin.instance is None:
            Admin.instance = Admin()

        return Admin.instance

    def HashPassWord(self, Password):
        string = \
            hashlib.sha256(Password.encode()).hexdigest()
        return string 

    #Login - Login
    def Login(self, username, password):
        Password = self.HashPassWord(password)
        query = "SELECT * FROM Admin WHERE Username = '{}' AND Password = '{}'".format(username, Password)
        records = Provider.ExecuteQuery(query)

        if records == -1: return -1 #lỗi khi query 
        
        if len(records) > 0:
            return True
        else:
            return False

    def CheckEmail(self, email):
        query = "SELECT * FROM Admin WHERE Email = '{}'".format(email)
        record = Provider.ExecuteOneQuery(query)

        if record == -1: return -1 #lỗi khi query 
        
        #Xét nếu có kq trả về -> len > 1 -> True
        if record is not None:
            return True
        else:
            return False

    #Login - Login
    def Login_GetUserName(self, username):
        query = "SELECT * FROM Admin WHERE Username = '{}'".format(username)
        record = Provider.ExecuteOneQuery(query)

        if record == -1: return -1 #lỗi khi query 

        if record is None:
            return False

        return True