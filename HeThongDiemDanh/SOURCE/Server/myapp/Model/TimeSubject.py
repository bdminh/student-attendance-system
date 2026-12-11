import os

from os.path import dirname 
from os.path import join
from os.path import abspath

import sys
sys.path.insert(0, abspath(join(dirname(__file__), '..')))

from myapp.Model import Provider

class TimeSubject():
    instance = None

    #Singleton
    def Instance():
        if TimeSubject.instance is None:
            TimeSubject.instance = TimeSubject()

        return TimeSubject.instance

    def GetListTimeSubject(self):
        query = "SELECT * FROM TimeSubject"
        records = Provider.ExecuteQuery(query)

        if records == -1: return -1 #lỗi khi query 
        if len(records) == 0: return None #rỗng 

        return records

    def GetByID(self, id):
        query = "SELECT * FROM TimeSubject WHERE IDTime = {}".format(id)
        record = Provider.ExecuteOneQuery(query)
        if record == -1: return -1 #lỗi khi query 
        
        return record

