import os

from os.path import dirname 
from os.path import join
from os.path import abspath

import sys
sys.path.insert(0, abspath(join(dirname(__file__), '..')))

from myapp.Model import Provider

class TimeWork():
    instance = None

    #Singleton
    def Instance():
        if TimeWork.instance is None:
            TimeWork.instance = TimeWork()

        return TimeWork.instance

    def GV_GetByID(self, idtimework):
        query = ("SELECT tw.IDCamera, c.Username, c.Password, c.IP, tw.Date, ts.Time, tw.Status, tw.MaLop, tw.IDTime "
                 "FROM (SELECT IDTimeWork, IDCamera, Date, IDTime, MaLop, Status FROM TimeWork WHERE IDTimeWork = {} AND IsActived = 1) as tw "
                 "JOIN (SELECT IDCamera, IP, Username, Password FROM Camera WHERE IsActived = 1) as c ON tw.IDCamera = c.IDCamera "
                 "JOIN TimeSubject ts ON ts.IDTime = tw.IDTime").format(idtimework)

        record = Provider.ExecuteOneQuery(query)

        if record == -1: return -1 #lỗi khi query 

        return record

    #GV - DiemDanh 
    def GV_CheckStatus(self, idtimework):
        query = "SELECT * FROM TimeWork WHERE IDTimeWork = {} AND Status = 1".format(idtimework)
        records = Provider.ExecuteQuery(query)

        if records == -1: return -1 #lỗi khi query 
        if len(records) == 1: return True

        return False

    def GV_UpdateStatus(self, idtimework):
        query = "UPDATE TimeWork SET Status = 1 WHERE IDTimeWork = {}".format(idtimework)
        msg = Provider.ExecuteNonQuery(query)
        return msg

    #GV - Diem Danh
    def GV_GetID(self, date, idtime, malop):
        query = ("SELECT tw.IDTimeWork, C.IP "
                 "FROM TimeWork tw JOIN Camera C ON tw.IDCamera = C.IDCamera "
                 "WHERE tw.Date = '{}' AND tw.IDTime = {} AND tw.MaLop = '{}'").format(date, idtime, malop)

        record = Provider.ExecuteOneQuery(query)
        
        if record == -1: return -1 #lỗi khi query 
        if record is None: return None, None #rỗng
        
        IDGLV = record[0]
        IP = record[1]
        
        return IDGLV, IP

    #GV - Thong Ke
    def GV_GetListDate(self, datefrom, dateto, malop):
        query = ("SELECT DISTINCT Date, MaLop "
                 "FROM TimeWork "
                 "WHERE Date >= '{}' AND Date <= '{}' AND MaLop = '{}'").format(datefrom, dateto, malop)
                 
        records = Provider.ExecuteQuery(query)

        if records == -1: return -1 #lỗi khi query        
        if len(records) == 0: return None #rỗng

        return records
    
    #Admin - Giờ làm việc
    def Admin_GetList(self):
        query = ("SELECT tw.IDTimeWork, tw.IDCamera, ts.Time, tw.Date, c.Room, tw.MaLop, s.Name "
                 "FROM Camera c JOIN TimeWork tw ON c.IDCamera = tw.IDCamera " 
                 "JOIN TimeSubject ts ON ts.IDTime = tw.IDTime "
                 "JOIN Subject s ON s.IDSubject = tw.IDSubject "
                 "WHERE tw.IsActived = 1 AND c.IsActived = 1 "
                 "ORDER BY tw.IDCamera, tw.date, ts.Time")
        
        records = Provider.ExecuteQuery(query)

        if records == -1: return -1 #lỗi khi query
        if len(records) == 0: return None #rỗng
         
        return records

    def Admin_Insert(self, idcamera, date, idtime, malop):
        query = "INSERT INTO TimeWork (IDCamera, Date, IDTime, MaLop, IDSubject, IsActived) VALUES ('{}', '{}', {}, '{}', 1, 1)".format(idcamera, date, idtime, malop)
        msg = Provider.ExecuteNonQuery(query)
        return msg 

    def Admin_Update(self, idtimework, idcamera, date, idtime, malop, idsubject):
        query = "UPDATE TimeWork SET Date = '{}', IDTime = {}, MaLop = '{}', IDCamera = {}, IDSubject = {} WHERE IDTimeWork = {}".format(date, idtime, malop, idcamera, idsubject, idtimework)
        msg = Provider.ExecuteNonQuery(query)
        return msg

    def Admin_Delete(self, idtimework):
        query = "DELETE FROM TimeWork WHERE IDTimeWork = {}".format(idtimework)
        msg = Provider.ExecuteNonQuery(query)
        return msg

    def Admin_DeActive(self, idtimework):
        query = "UPDATE TimeWork SET IsActived = 0 WHERE IDTimeWork = {}".format(idtimework)
        msg = Provider.ExecuteNonQuery(query)
        return msg

    def Admin_Deactive_Camera(self, idcamera): 
        query = "UPDATE TimeWork SET IsActived = 0 WHERE IDCamera = {}".format(idcamera)
        msg = Provider.ExecuteNonQuery(query)
        return msg

    def Admin_Check(self, idcamera, malop, date, idtime):
        query = ("SELECT * "
                 "FROM TimeWork "
                 "WHERE Date = '{}' AND IDTime = {} AND MaLop = '{}' "
                 "AND IsActived = 1 AND IDCamera = {}").format(date, idtime, malop, idcamera)
        
        records = Provider.ExecuteQuery(query)
        
        if records == -1: return -1 #lỗi khi query 
        if len(records) == 1: return True

        return False

    def Admin_Check_Update(self, idtimework, idcamera, malop, date, idtime):
        query = ("SELECT * "
                 "FROM TimeWork "
                 "WHERE Date = '{}' AND IDTime = {} AND MaLop = '{}' "
                 "AND IsActived = 1 AND IDTimeWork = {} AND IDCamera = {}").format(date, idtime, malop, idtimework, idcamera)
        
        records = Provider.ExecuteQuery(query)
        
        if records == -1: return -1 #lỗi khi query 
        if len(records) == 1: return True

        return False

    #GV - Diem Danh
    def GV_GetIDGLV(self, date, idtime, malop):
        query = ("SELECT tw.IDTimeWork, c.IDCamera, c.Username, c.Password, C.IP, tw.Status, ts.Time "
                 "FROM TimeWork tw "
                 "JOIN Camera C on tw.IDCamera = C.IDCamera "
                 "JOIN TimeSubject ts ON ts.IDTime = tw.IDTime "
                 "WHERE tw.Date = '{}' AND tw.IDTime = {} and tw.MaLop = '{}' AND tw.IsActived = 1").format(date, idtime, malop)
                  
        record = Provider.ExecuteOneQuery(query)
        
        if record == -1: return -1 #lỗi khi query 
        if record is None: return None, None #rỗng
        
        return record

    #GV - Thong Ke
    def GV_GetDSNgay(self, datefrom, dateto, malop):
        query = "SELECT DISTINCT Date, MaLop FROM TimeWork WHERE Date >= '{}' AND Date <= '{}' AND MaLop = '{}' AND Status = 1 AND IsActived = 1".format(datefrom, dateto, malop)
        records = Provider.ExecuteQuery(query)

        if records == -1: return -1 #lỗi khi query        
        if len(records) == 0: return None #rỗng

        return records

    #GV - Thong Ke
    def GV_GetDSGioLamViecTheoLop(self, date, malop):
        query = ("SELECT ts.Time, s.Name "
                 "FROM (SELECT IDTime, IDSubject FROM TimeWork WHERE MaLop = '{}' AND Date = '{}' AND Status = 1 AND IsActived = 1) AS tw " 
                 "JOIN TimeSubject ts ON ts.IDTime = tw.IDTime "
                 "JOIN Subject s ON s.IDSubject = tw.IDSubject "
                 "ORDER BY ts.Time, s.Name").format(malop, date)

        records = Provider.ExecuteQuery(query)

        if records == -1: return -1 #lỗi khi query 
        if len(records) == 0: return None #rỗng

        return records
