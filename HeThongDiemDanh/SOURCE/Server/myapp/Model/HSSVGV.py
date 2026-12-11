import os

#Khoi tao duong dan de import cac module khac vao
from os.path import dirname
from os.path import join
from os.path import abspath

import sys
sys.path.insert(0, abspath(join(dirname(__file__), '..')))

import hashlib

from myapp.Model import Provider

class HSSV():
    instance = None

    #Singleton
    def Instance():
        if HSSV.instance is None:
            HSSV.instance = HSSV()

        return HSSV.instance

    def HashPassWord(self, Password):
        string = \
            hashlib.sha256(Password.encode()).hexdigest()
        return string 

    #Login - Login
    def Login(self, username, password):
        Password = self.HashPassWord(password)
        query = "SELECT * FROM HSSVGV WHERE Username = '{}' and Password = '{}' AND Type = 1 AND IsActived = 1".format(username, Password)
        records = Provider.ExecuteQuery(query)
        
        if records == -1: return -1 #lỗi khi query

        #Xét nếu có kq trả về -> len > 1 -> True
        if len(records) > 0:
            return True
        else:
            return False

    def CheckEmail(self, email):
        query = "SELECT * FROM HSSVGV WHERE Email = '{}' AND IsActived = 1".format(email)
        record = Provider.ExecuteOneQuery(query)
        
        if record == -1: return -1 #lỗi khi query 

        #Xét nếu có kq trả về -> len > 1 -> True
        if record is None:
            return False
        else:
            return True

    #thông tin khi login của HS 
    def Login_GetThongTin(self, username, password):
        Password = self.HashPassWord(password)
        query = "SELECT * FROM HSSVGV WHERE Username = '{}' AND Password = '{}' AND IsActived = 1".format(username, Password)
        record = Provider.ExecuteOneQuery(query)

        if record == -1: return -1 #lỗi khi query 
        if record is None: return None #rỗng
        
        return record

    def Login_GetUserName(self, username):
        query = "SELECT * FROM HSSVGV WHERE Username = '{}' AND IsActived = 1".format(username)
        record = Provider.ExecuteOneQuery(query)

        if record == -1: return -1 #lỗi khi query 

        if record is None: #rỗng
            return False

        return True

    #HSSV - Thông tin HS 
    def HSSV_Get(self, username):
        query = ("SELECT MaLop, MaSo, Lastname, Name, DateOfBirth, Email, Phone "
                 "FROM HSSVGV "
                 "WHERE Username = '{}' AND IsActived = 1").format(username)

        records = Provider.ExecuteQuery(query)

        if records == -1: return -1 #lỗi khi query 
        if records is None: return None #rỗng

        return records

    def HSSV_GetID(self, username):
        query = "SELECT * FROM HSSVGV WHERE Username = '{}' AND IsActived = 1".format(username)
        record = Provider.ExecuteOneQuery(query)
        
        if record == -1: return -1 #lỗi khi query 
        if record is None: return None #rỗng

        return record[0]

    def GetByMaLopMaSo(self, malop, maso):
        query = "SELECT ID FROM HSSVGV WHERE MaLop = '{}' AND MaSo = '{}' AND IsActived = 1".format(malop, maso)

        record = Provider.ExecuteOneQuery(query)
        
        if record == -1: return -1 #lỗi khi query 
        if len(record) == 0: return None #rỗng

        return record[0]

    def GV_CheckUsername(self, username, idtimework):
        query = ("SELECT * " 
                 "FROM HSSVGV hs "
                 "JOIN TimeWork tw ON hs.MaLop = tw.MaLop "
                 "WHERE tw.idtimework = {} AND hs.username = '{}' AND hs.IsActived = 1").format(idtimework, username)

        records = Provider.ExecuteQuery(query)
        
        if records == -1: return -1 #lỗi khi query 
        if len(records) == 1: return True

        return False

    #GV - HSSV
    def GV_GetList(self, malop):
        query = ("SELECT ID, MaLop, MaSo, LastName, Name, DateOfBirth, Email, Phone "
                 "FROM HSSVGV "
                 "WHERE MaLop = '{}' AND IsActived = 1 AND Type = 1 "
                 "ORDER BY MaLop").format(malop)

        records = Provider.ExecuteQuery(query)

        if records == -1: return -1 #lỗi khi query 
        if len(records) == 0: return None #rỗng

        return records 

    #GV - HSSV
    def GV_GetListClass(self):
        query = "SELECT DISTINCT MaLop FROM HSSVGV WHERE Type = 1 AND IsActived = 1"
        records = Provider.ExecuteQuery(query)
        
        if records == -1: return -1 #lỗi khi query 
        if len(records) == 0: return None #rỗng

        return records 

    #GV - HSSV
    def GV_Insert(self, malop, maso, lastname, name, dateofbirth, phone, email):
        query = ("INSERT INTO HSSVGV "
                 "(MaLop, MaSo, Lastname, Name, DateOfBirth, Phone, Email, Type, IsActived) "
                 "VALUES "
                 "('{}', '{}', '{}', '{}', '{}', '{}', '{}', 1, 1)").format(malop, maso, lastname, name, dateofbirth, phone, email)
        
        msg = Provider.ExecuteNonQuery(query)
        return msg

    #GV - HSSV
    def GV_Update(self, idhssv, malop, maso, lastname, name, dateofbirth, phone, email):
        query = ("UPDATE HSSVGV "
                 "SET MaLop = '{}', MaSo = '{}', LastName = '{}', Name = '{}', DateOfBirth = '{}', Phone = '{}', Email = '{}' "
                 "WHERE ID = {} ").format(malop, maso, lastname, name, dateofbirth, phone, email, idhssv)

        msg = Provider.ExecuteNonQuery(query)
        return msg

    #GV - HSSV
    def GV_DeActive(self, idhssv):
        query = ("UPDATE HSSVGV "
                 "SET IsActived = 0, MaLop = '-1', MaSo = '-1' "
                 "WHERE ID = {}").format(idhssv)

        msg = Provider.ExecuteNonQuery(query)
        return msg

    #GV - HSSV
    def GV_Check(self, malop, maso):
        query = ("SELECT * "
                 "FROM HSSVGV "
                 "WHERE MaLop = '{}' AND MaSo = '{}' AND IsActived = 1 AND Type = 1").format(malop, maso)
        
        records = Provider.ExecuteQuery(query)
        
        if records == -1: return -1 #lỗi khi query 
        if len(records) == 1: return True

        return False

    #GV - HSSV
    def GV_Check_Update(self, idhssv, malop, maso):
        query = ("SELECT * "
                 "FROM HSSVGV "
                 "WHERE ID = {} AND MaLop = '{}' AND MaSo = '{}' AND IsActived = 1 AND Type = 1").format(idhssv, malop, maso)

        records = Provider.ExecuteQuery(query)
        
        if records == -1: return -1 #lỗi khi query 
        if len(records) == 1: return True

        return False

    #GV - Danh Sach Diem Danh
    # def GV_Update(self, malop, maso, lastname, name, dateofbirth, phone, email):
    #     query = ("UPDATE HSSVGV " 
    #              "SET LastName = '{}', Name = '{}', DateOfBirth = '{}', Phone = '{}', Email = '{}' "
    #              "WHERE MaSo = '{}' AND MaLop = '{}'").format(lastname, name, dateofbirth, phone, email, maso, malop)
        
    #     msg = Provider.ExecuteNonQuery(query)
    #     return msg

    def Admin_GetAll(self):
        query = "SELECT * FROM HSSVGV WHERE Status = 0 AND IsActived = 1 AND Type = 1"
        records = Provider.ExecuteQuery(query)

        if records == -1: return -1 #lỗi khi query 
        if len(records) == 0: return None #rỗng
        
        return records
        
    #Admin - Cap Tai Khoan 
    def Admin_GetList(self, malop):
        query = ("SELECT MaLop, MaSo, LastName, Name, Username, Status "
                 "FROM HSSVGV " 
                 "WHERE Type = 1 AND MaLop = '{}' AND IsActived = 1 "
                 "ORDER BY MaSo").format(malop)

        records = Provider.ExecuteQuery(query)

        if records == -1: return -1 #lỗi khi query 
        if len(records) == 0: return None #rỗng
        
        return records

    #Admin - Cap Tai Khoan
    def Admin_GetListById(self, malop, maso):
        query = "SELECT * FROM HSSVGV WHERE MaLop = '{}' AND MaSo = '{}' AND IsActived = 1".format(malop, maso)
        records = Provider.ExecuteOneQuery(query)

        if records == -1: return -1 #lỗi khi query 
        if len(records) == 0: return None #rỗng
        
        return records

    #Admin - Cap Tai Khoan 
    def Admin_Insert(self, malop, maso, username, password):
        Password = self.HashPassWord(password)
        query = ("INSERT INTO HSSVGV "
                 "(MaLop, MaSo, Username, Password) "
                 "VALUES "
                 "('{}', '{}', '{}', '{}')").format(malop, maso, username, password)
        
        msg = Provider.ExecuteNonQuery(query)
        return msg  

    #Admin - Cap Tai Khoan  
    def Admin_Update(self, malop, maso, username, password):
        query = "UPDATE HSSVGV SET Username = '{}', Password = '{}', Status = 1 WHERE MaLop = '{}' AND MaSo = '{}'".format(username, password, malop, maso)
        msg = Provider.ExecuteNonQuery(query)
        return msg

    #Admin - Cap Tai Khoan  
    def Admin_GetDateOfBirthById(self, malop, maso):
        query = "SELECT DateOfBirth FROM HSSVGV WHERE MaLop = '{}' AND MaSo = '{}' AND IsActived = 1".format(malop, maso)
        record = Provider.ExecuteOneQuery(query)

        if record == -1: return -1 #lỗi khi query 
        if record is None: return None

        return record[0]

    #Admin - Cap Tai Khoan  
    def Admin_ConvertNgaySinh(self, dateofbirth):
        year, month, day = (str(i) for i in dateofbirth.split('-'))
        return "{}{}{}".format(day, month, year)

    def Admin_CheckIsActive(self, malop, maso):
        query = "SELECT * FROM HSSVGV WHERE MaLop = '{}' AND MaSo = '{}' AND Status = 1 AND IsActived = 1".format(malop, maso)
        record = Provider.ExecuteOneQuery(query)

        if record == -1: return -1 #lỗi khi query 
        if record is None: return None

        if len(record) > 0:
            return True

        return False

    #Admin - Cap Tai Khoan  
    def Admin_CapTaiKhoanHS(self, malop, maso):
        if not self.Admin_CheckIsActive(malop, maso):
            UserName = malop + maso
            DateOfBirth = self.Admin_ConvertNgaySinh(self.Admin_GetDateOfBirthById(malop, maso))
            Password = self.HashPassWord(DateOfBirth)
            query = "UPDATE HSSVGV SET Username = '{}', Password = '{}', Status = 1 WHERE MaLop = '{}' AND MaSo = '{}' AND IsActived = 1".format(UserName, Password, malop, maso)
            msg = Provider.ExecuteNonQuery(query)
            return msg
        
        return "Ok"

class GiaoVien():
    instance = None

    #Singleton
    def Instance():
        if GiaoVien.instance is None:
            GiaoVien.instance = GiaoVien()

        return GiaoVien.instance

    def HashPassWord(self, Password):
        string = \
            hashlib.sha256(Password.encode()).hexdigest()
        return string

    #Login - Login
    def Login(self, username, password):
        Password = self.HashPassWord(password)
        query = "SELECT * FROM HSSVGV WHERE Username = '{}' AND Password = '{}' AND Type = 2".format(username, Password)
        records = Provider.ExecuteQuery(query)

        if records == -1: return -1 #lỗi khi query
        
        if len(records) > 0:
            return True
        else:
            return False

    def Login_GetUserName(self, username):
        query = "SELECT * FROM HSSVGV WHERE Username = '{}'".format(username)
        record = Provider.ExecuteOneQuery(query)

        if record == -1: return -1 #lỗi khi query 
        
        if record is None: 
            return False

        return True

    def CheckEmail(self, email):
        query = "SELECT * FROM HSSVGV WHERE Email = '{}'".format(email)
        record = Provider.ExecuteOneQuery(query)

        if record == -1: return -1 #lỗi khi query 
        
        #Xét nếu có kq trả về -> len > 1 -> True
        if record is None:
            return True
        else:
            return False

    #GV - Điểm danh
    def GetIDGV(self, username):
        query = "SELECT ID FROM HSSVGV WHERE Username = '{}'".format(username)
        record = Provider.ExecuteOneQuery(query)

        if record == -1: return -1 #lỗi khi query 
        if record is None: return None
        
        return record[0]

    def GetByUsername(self, username):
        query = "SELECT * FROM HSSVGV WHERE Username = '{}' AND Type = 2".format(username)
        record = Provider.ExecuteOneQuery(query)

        if record == -1: return -1 #lỗi khi query 
        if record is None: return None
        
        return record

class GiaoVu():
    instance = None

    #Singleton
    def Instance():
        if GiaoVu.instance is None:
            GiaoVu.instance = GiaoVu()

        return GiaoVu.instance

    def HashPassWord(self, Password):
        string = \
            hashlib.sha256(Password.encode()).hexdigest()
        return string

    #Login - Login
    def Login(self, username, password):
        Password = self.HashPassWord(password)
        query = "SELECT * FROM HSSVGV WHERE Username = '{}' AND Password = '{}' AND Type = 3".format(username, Password)
        records = Provider.ExecuteQuery(query)
        
        if records == -1: return -1 #lỗi khi query 
        
        if len(records) > 0:
            return True
        else:
            return False

    def CheckEmail(self, email):
        query = "SELECT * FROM HSSVGV WHERE Email = '{}'".format(email)
        record = Provider.ExecuteOneQuery(query)
        if record == -1: return -1 #lỗi khi query 

        #Xét nếu có kq trả về -> len > 1 -> True
        if record is None:
            return True
        else:
            return False

    def Login_GetUserName(self, username):
        query = "SELECT * FROM HSSVGV WHERE Username = '{}'".format(username)
        record = Provider.ExecuteOneQuery(query)

        if record == -1: return -1 #lỗi khi query 
        
        if record is None:
            return False
        else:
            return True 
           



