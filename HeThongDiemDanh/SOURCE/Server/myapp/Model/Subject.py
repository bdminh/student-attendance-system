import os

from os.path import dirname 
from os.path import join
from os.path import abspath

import sys
sys.path.insert(0, abspath(join(dirname(__file__), '..')))

from myapp.Model import Provider

class Subject():
    instance = None

    #Singleton
    def Instance():
        if Subject.instance is None:
            Subject.instance = Subject()

        return Subject.instance

    def Admin_GetListSubject(self):
        query = "SELECT * FROM Subject"
        
        records = Provider.ExecuteQuery(query)
        
        if records == -1: return -1 #lỗi khi query 
        if len(records) == 0: return None #rỗng

        return records 