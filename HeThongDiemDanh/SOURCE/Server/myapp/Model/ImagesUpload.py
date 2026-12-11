import os

from os.path import dirname 
from os.path import join
from os.path import abspath

import sys
sys.path.insert(0, abspath(join(dirname(__file__), '..')))

from myapp.Model import Provider

class ImagesUpload():
    instance = None

    #Singleton
    def Instance():
        if ImagesUpload.instance is None:
            ImagesUpload.instance = ImagesUpload()

        return ImagesUpload.instance

    #HSSV - Post Ảnh
    def HSSV_GetListByUsername(self, username):
        query = ("SELECT i.IDImage, i.Path, i.Dateupload "
                 "FROM HSSVGV hs JOIN ImagesUpload i on hs.ID = i.IDHSSV "
                 "WHERE hs.Username = '{}'").format(username)
                 
        records = Provider.ExecuteQuery(query)
        
        if records == -1: return -1 #lỗi khi query 
        if len(records) == 0: return None #rỗng

        return records 

    def HSSV_GetImageById(self, id):
        query = "SELECT * FROM ImagesUpload WHERE IDImage = {}".format(id)
        record = Provider.ExecuteOneQuery(query)

        if record == -1: return -1 #lỗi khi query 
        if len(record) == 0: return None #rỗng

        return record

    def HSSV_InsertImage(self, idhssv, path, date):
        query = "INSERT INTO ImagesUpload ('IDHSSV', 'Path', 'DateUpload') VALUES ({}, '{}', '{}')".format(idhssv, path, date)
        msg = Provider.ExecuteNonQuery(query)
        return msg

    def HSSV_DeleteImage(self, idanh):
        query = "DELETE FROM ImagesUpload WHERE IDImage = {}".format(idanh)
        msg = Provider.ExecuteNonQuery(query)
        return msg







