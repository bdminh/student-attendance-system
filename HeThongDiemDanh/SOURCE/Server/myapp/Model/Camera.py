import os

from os.path import dirname 
from os.path import join
from os.path import abspath

import sys
sys.path.insert(0, abspath(join(dirname(__file__), '..')))

from myapp.Model import Provider

class Camera():
    instance = None

    #Singleton
    def Instance():
        if Camera.instance is None:
            Camera.instance = Camera()

        return Camera.instance

    #Admin - Camera
    def Admin_GetList(self):
        query = "SELECT * FROM Camera WHERE IsActived = 1 ORDER BY Room"
        records = Provider.ExecuteQuery(query)

        if records == -1: return -1 #lỗi khi query 
        if len(records) == 0: return None #rỗng
        
        return records    

    #Admin - Camera
    def Admin_CheckID(self, idcamera):
        query = "SELECT * FROM Camera WHERE IDCamera = {} AND IsActived = 1".format(idcamera)
        records = Provider.ExecuteQuery(query)

        if records == -1: return -1 #lỗi khi query 
        
        if len(records) > 0:
            return True
        else:
            return False

    #Admin - Camera 
    def Admin_CheckIP(self, ip):
        query = "SELECT * FROM Camera WHERE IP = '{}' AND IsActived = 1".format(ip)
        records = Provider.ExecuteQuery(query)

        if records == -1: return -1 #lỗi khi query 

        if len(records) > 0:
            return True
        else:
            return False

    def CheckIDCamera_Update(self, id, ip):
        query = "SELECT * FROM Camera WHERE IDCamera = {} AND IP = '{}'".format(id, ip)
        
        records = Provider.ExecuteQuery(query)

        if records == -1: return -1 #lỗi khi query 
        if len(records) == 0: return False #Không trùng

        return True

    #Admin - Camera
    def Admin_Insert(self, ip, room, username, password):
        query = "INSERT INTO Camera ('IP', 'Room', 'Username', 'Password', 'Status', 'IsActived') VALUES ('{}', '{}', '{}', '{}', 2, 1)".format(ip, room, username, password)
        msg = Provider.ExecuteNonQuery(query)
        return msg

    #Admin - Camera
    def Admin_UpdateStatus(self, status, idcamera):
        query = "UPDATE Camera SET Status = {} WHERE IDCamera = {}".format(status, idcamera)
        msg = Provider.ExecuteNonQuery(query)
        return msg

    #Admin - Camera
    def Admin_Update(self, idcamera, ip, room, username, password):
        query = "UPDATE Camera SET IP = '{}', Room = '{}', Username = '{}', Password = '{}', Status = 2 WHERE IDCamera = {}".format(ip, room, username, password, idcamera)
        msg = Provider.ExecuteNonQuery(query)
        return msg

    #Admin - Camera
    def Admin_Delete(self, idcamera):
        query = "DELETE FROM Camera WHERE IDCamera = {}".format(idcamera)
        msg = Provider.ExecuteNonQuery(query)
        return msg

    #Admin - Camera
    def Admin_Deactive(self, idcamera):
        query = "UPDATE Camera SET IsActived = 0 WHERE IDCamera = {}".format(idcamera)
        msg = Provider.ExecuteNonQuery(query)
        return msg

    #Admin - GioLamViec
    def Admin_GetListID(self):
        query = "SELECT IDCamera FROM Camera WHERE IsActived = 1"
        records = Provider.ExecuteQuery(query)

        if records == -1: return -1 #lỗi khi query 
        if len(records) == 0: return None #rỗng
        
        return records    









