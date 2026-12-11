import os

from os.path import dirname 
from os.path import join
from os.path import abspath

import sys
sys.path.insert(0, abspath(join(dirname(__file__), '..')))

from myapp.Model import Provider
from myapp.init import app

app.config['JSON_AS_ASCII'] = False

class DSDD():
    instance = None

    #Singleton
    def Instance():
        if DSDD.instance is None:
            DSDD.instance = DSDD()

        return DSDD.instance

    #GV - Thống kê
    def GV_GetDanhSachDiemDanhTheoTiet(self, idtimework, malop, date, idtime):
        query = ("SELECT DSHS.MaSo, DSHS.LastName, DSHS.Name, DSDD.Status, DSGV.Name, DSDD.NhanXet, DSDD.image, DSDD.image3x4 "
                 "FROM (SELECT IDHSSV, IDTimeWork, Status, IDGV, NhanXet, image, image3x4 FROM DSDiemDanh WHERE IDTimeWork = {}) AS DSDD "
                 "JOIN (SELECT IDTimeWork, Date, IDTime FROM TimeWork WHERE Date = '{}' AND IDTime = {} AND MaLop = '{}') AS tw ON DSDD.IDTimeWork = tw.IDTimeWork "
                 "JOIN (SELECT MaLop, MaSo, LastName, Name, ID FROM HSSVGV WHERE MaLop = '{}' AND IsActived = 1) AS DSHS ON DSHS.ID = DSDD.IDHSSV "
                 "JOIN (SELECT ID, LastName, Name FROM HSSVGV WHERE Type = 2) AS DSGV ON DSGV.ID = DSDD.IDGV "
                 "ORDER BY DSHS.ID, tw.Date, tw.IDTime").format(idtimework, date, idtime, malop, malop)

        records = Provider.ExecuteQuery(query)

        if records == -1: return -1 #lỗi khi query 
        if len(records) == 0: return None #rỗng

        return records  

    #GV - Thống kê
    def GV_GetDanhSachDiemDanhTheoTietUnknown(self, idtimework, malop, date, idtime):
        query = ("SELECT DSDD.IDHSSV, DSDD.Status, DSGV.Name, DSDD.NhanXet, DSDD.image, DSDD.image3x4 "
                 "FROM DSDiemDanh DSDD "
                 "JOIN (SELECT ID, LastName, Name FROM HSSVGV WHERE Type = 2) AS DSGV ON DSGV.ID = DSDD.IDGV WHERE IDTimeWork = {} "
                 "EXCEPT "
                 "SELECT DSDD.IDHSSV, DSDD.Status, DSGV.Name, DSDD.NhanXet, DSDD.image, DSDD.image3x4 "
                 "FROM (SELECT IDHSSV, IDTimeWork, Status, IDGV, NhanXet, image, image3x4 FROM DSDiemDanh WHERE IDTimeWork = {}) AS DSDD "
                 "JOIN (SELECT IDTimeWork FROM TimeWork WHERE Date = '{}' AND IDTime = {} AND MaLop = '{}') AS tw ON DSDD.IDTimeWork = tw.IDTimeWork "
                 "JOIN (SELECT ID, LastName, Name FROM HSSVGV WHERE Type = 2) AS DSGV ON DSGV.ID = DSDD.IDGV ").format(idtimework, idtimework, date, idtime, malop)
        
        records = Provider.ExecuteQuery(query)
        
        if records == -1: return -1 #lỗi khi query 
        if len(records) == 0: return None #rỗng

        return records

    #GV - Thống kê
    def GV_GetDanhSachDiemDanhTheoNgay(self, malop, date):
        query = ("SELECT DSHS.MaSo, DSHS.LastName, DSHS.Name, tw.Date, tw.IDTime, DSDD.Status "
                 "FROM (SELECT IDHSSV, IDTimeWork, Status, IDGV, NhanXet FROM DSDiemDanh) AS DSDD "
                 "JOIN (SELECT IDTimeWork, Date, IDTime FROM TimeWork WHERE Date = '{}' AND MaLop = '{}' AND Status = 1 AND IsActived = 1) AS tw ON DSDD.IDTimeWork = tw.IDTimeWork "
                 "JOIN (SELECT MaSo, LastName, Name, ID FROM HSSVGV WHERE MaLop = '{}' AND IsActived = 1) AS DSHS ON DSHS.ID = DSDD.IDHSSV "
                 "ORDER BY DSHS.ID, tw.Date, tw.IDTime").format(date, malop, malop)

        records = Provider.ExecuteQuery(query)

        if records == -1: return -1 #lỗi khi query 
        if len(records) == 0: return None #rỗng

        return records  

    #GV - Thống kê
    def GV_GetDSDiemDanhFromTo(self, datefrom, dateto, malop):   
        query = ("SELECT DSHS.MaSo, DSHS.LastName, DSHS.Name, tw.Date, tw.IDTime, DSDD.Status, DSDD.NhanXet " 
                 "FROM (SELECT IDHSSV, IDTimeWork, Status, IDGV, NhanXet FROM DSDiemDanh) AS DSDD "
                 "JOIN (SELECT IDTimeWork, Date, IDTime FROM GioLamViec WHERE Date <= '{}' AND Date >= '{}' AND MaLop = '{}') AS tw ON DSDD.IDTimeWork = tw.IDTimeWork "
                 "JOIN (SELECT MaLop, MaSo, LastName, Name, ID FROM HSSVGV WHERE MaLop = '{}') AS DSHS ON DSHS.ID = DSDD.IDHSSV "
                 "ORDER BY DSHS.MaSo, tw.Date, tw.IDTime").format(dateto, datefrom, malop, malop)

        records = Provider.ExecuteQuery(query)

        if records == -1: return -1 #lỗi khi query 
        if len(records) == 0: return None #rỗng

        return records  

    #GV - Thống kê
    def GV_GetDSLopCanDiemDanh(self, malop):
        query = ("SELECT DISTINCT hs.MaSo, hs.LastName, hs.Name "
                 "FROM (SELECT MaSo, LastName, Name, ID FROM HSSVGV WHERE MaLop = '{}' AND IsActived = 1) as hs "
                 "JOIN DSDiemDanh dd ON dd.IDHSSV = hs.ID "
                 "ORDER BY MaSo").format(malop)

        records = Provider.ExecuteQuery(query)

        if records == -1: return -1 #lỗi khi query 
        if len(records) == 0: return None #rỗng
        
        return records
 
    def StatisticByDay(self, date, malop):
        query =  ("SELECT DSHS.MaSo, DSHS.LastName, DSHS.Name, tw.Date, ts.Time, s.Name, DSDD.Status, DSDD.NhanXet "
                  "FROM (SELECT IDHSSV, IDTimeWork, Status, IDGV, NhanXet FROM DSDiemDanh) AS DSDD "
                  "JOIN (SELECT IDTImeWork, Date, IDTime, IDSubject FROM TimeWork WHERE Date = '{}' AND MaLop = '{}' AND Status = 1 AND IsActived = 1) AS tw ON DSDD.IDTimeWork = tw.IDTimeWork "
                  "JOIN (SELECT MaLop, MaSo, LastName, Name, ID FROM HSSVGV WHERE MaLop = '{}') AS DSHS ON DSHS.ID = DSDD.IDHSSV "
                  "JOIN TimeSubject AS ts ON ts.IDTime = tw.IDTime "
                  "JOIN (SELECT * FROM Subject) AS s ON s.IDSubject = tw.IDSubject "
                  "ORDER BY tw.Date, tw.IDTIme").format(date, malop, malop)

        records = Provider.ExecuteQuery(query)

        if records == -1: return -1 #lỗi khi query 
        if len(records) == 0: return None #rỗng

        return records  

    def CheckElements(self, records): #them 0 neu khong co
        res = []

        for (a, b, c, d) in records:
            if d is None:
                temp = (a, b, c, 0) 
            else:
                temp = (a, b, c, d)
            
            res.append(temp)
        
        return res 

    def AddToList(self, recordsc, recordsv):
        res = []
        
        flag = False
        
        if len(recordsc) > len(recordsv):
            for (a, b, c, d) in recordsc:
                flag = False
                for (e, f, g, h) in recordsv:
                    if a == e and b == f and c == g:
                        temp = (a, b, c, d, h)
                        res.append(temp)  
                        flag = True                      
                        break

                if not flag:
                    temp = (a, b, c, d, 0)
                    res.append(temp)
        else:
            for (a, b, c, d) in recordsv:
                flag = False
                for (e, f, g, h) in recordsc:
                    if a == e and b == f and c == g:
                        temp = (a, b, c, h, d)
                        res.append(temp)
                        flag = True
                        break

                if not flag:  
                    temp = (a, b, c, 0, d)
                    res.append(temp)

        return res 

    def StatisticByDayBySubject(self, date, malop):
        queryc = ("SELECT tw.Date, Time.Name, s.Name, COUNT(DSDD.IDHSSV) AS SLC "
                 "FROM (SELECT IDTimeWork, Date, IDTime, IDSubject FROM TimeWork WHERE Date = '{}' AND MaLop = '{}' AND Status = 1 AND IsActived = 1) AS tw " 
                 "JOIN (SELECT * FROM TimeSubject) AS Time ON Time.IDTime = tw.IDTime "
                 "JOIN (SELECT * FROM Subject) AS s ON s.IDSubject = tw.IDSubject "
                 "JOIN (SELECT IDHSSV, IDTimeWork, Status FROM DSDiemDanh WHERE Status = 'c') AS DSDD ON DSDD.IDTimeWork = tw.IDTimeWork "
                 "GROUP BY tw.IDTimeWork "
                 "ORDER BY tw.Date, tw.IDTime").format(date, malop)

        recordsc = Provider.ExecuteQuery(queryc)

        queryv = ("SELECT tw.Date, Time.Name, s.Name, COUNT(DSDD.IDHSSV) AS SLV "
                 "FROM (SELECT IDTimeWork, Date, IDTime, IDSubject FROM TimeWork WHERE Date = '{}' AND MaLop = '{}' AND Status = 1 AND IsActived = 1) AS tw " 
                 "JOIN (SELECT * FROM TimeSubject) AS Time ON Time.IDTime = tw.IDTime "
                 "JOIN (SELECT * FROM Subject) AS s ON s.IDSubject = tw.IDSubject "
                 "JOIN (SELECT IDHSSV, IDTimeWork, Status FROM DSDiemDanh WHERE Status = 'v') AS DSDD ON DSDD.IDTimeWork = tw.IDTimeWork "
                 "GROUP BY tw.IDTimeWork "
                 "ORDER BY tw.Date, tw.IDTime").format(date, malop)

        recordsv = Provider.ExecuteQuery(queryv)

        if (recordsv or recordsc) == -1: return -1 #lỗi khi query 
        if (len(recordsc) or len(recordsv)) == 0: return None #rỗng

        recordsc = self.CheckElements(recordsc)
        recordsv = self.CheckElements(recordsv)

        result = self.AddToList(recordsc, recordsv)

        return result

    def CheckElements_1(self, records): #them 0 neu khong co
        res = []

        for (a, b, c, d, e) in records:
            if e is None:
                temp = (a, b, c, d, 0) 
            else:
                temp = (a, b, c, d, e)
            
            res.append(temp)
        
        return res 

    def AddToList_1(self, recordsc, recordsv):
        res = []

        flag = False

        for (a, b, c, d, e) in recordsc:
            flag = False
            for (g, h, j, k, x) in recordsv:
                if a == g and b == h and c == j and d == k:
                    temp = (a, b, c, d, e, x)
                    res.append(temp)
                    flag = True
                    break

            if not flag:
                temp = (a, b, c, d, e, 0)
                res.append(temp)

        for (a, b, c, d, e) in recordsv:
            flag = False
            for (g, h, j, k, x) in recordsc:
                if a == g and b == h and c == j and d == k:
                    temp = (a, b, c, d, x, e)
                    res.append(temp)
                    flag = True
                    break

            if not flag:
                temp = (a, b, c, d, 0, e)
                res.append(temp)

        result = [tuple(x) for x in set(tuple(x) for x in res)]
        result.sort(key = lambda tup: (tup[0], tup[1], tup[2], tup[3]))
        return result #list(set(res)).sort()

    def StatisticByDayByStudent(self, date, malop):
        queryc = ("SELECT DSHS.MaSo, DSHS.LastName, DSHS.Name, s.Name, COUNT(DSDD.IDHSSV) AS SLC "
                 "FROM (SELECT IDTimeWork, IDTime, IDSubject FROM TimeWork WHERE Date = '{}' AND MaLop = '{}' AND Status = 1 AND IsActived = 1) as tw "
                 "JOIN (SELECT * FROM TimeSubject) AS Time ON Time.IDTime = tw.IDTime "
                 "JOIN (SELECT * FROM Subject) AS s ON s.IDSubject = tw.IDSubject "
                 "JOIN (SELECT IDDiemDanh, IDHSSV, IDTimeWork, Status FROM DSDiemDanh WHERE Status = 'c') AS DSDD ON tw.IDTimeWork = DSDD.IDTimeWork "
                 "JOIN (SELECT ID, MaSo, LastName, Name FROM HSSVGV WHERE MaLop = '{}') AS DSHS ON DSDD.IDHSSV = DSHS.ID "
                 "GROUP BY DSHS.ID, tw.IDSubject "
                 "ORDER BY DSHS.MaSo, tw.IDSubject").format(date, malop, malop)

        recordsc = Provider.ExecuteQuery(queryc)

        queryv = ("SELECT DSHS.MaSo, DSHS.LastName, DSHS.Name, s.Name, COUNT(DSDD.IDHSSV) AS SLC "
                 "FROM (SELECT IDTimeWork, IDTime, IDSubject FROM TimeWork WHERE Date = '{}' AND MaLop = '{}' AND Status = 1 AND IsActived = 1) as tw "
                 "JOIN (SELECT * FROM TimeSubject) AS Time ON Time.IDTime = tw.IDTime "
                 "JOIN (SELECT * FROM Subject) AS s ON s.IDSubject = tw.IDSubject "
                 "JOIN (SELECT IDDiemDanh, IDHSSV, IDTimeWork, Status FROM DSDiemDanh WHERE Status = 'v') AS DSDD ON tw.IDTimeWork = DSDD.IDTimeWork "
                 "JOIN (SELECT ID, MaSo, LastName, Name FROM HSSVGV WHERE MaLop = '{}') AS DSHS ON DSDD.IDHSSV = DSHS.ID "
                 "GROUP BY DSHS.ID, tw.IDSubject "
                 "ORDER BY DSHS.MaSo, tw.IDSubject").format(date, malop, malop)

        recordsv = Provider.ExecuteQuery(queryv)

        if (recordsv or recordsc) == -1: return -1 #lỗi khi query 
        if (len(recordsc) or len(recordsv)) == 0: return None #rỗng

        recordsc = self.CheckElements_1(recordsc)
        recordsv = self.CheckElements_1(recordsv)

        result = self.AddToList_1(recordsc, recordsv)

        return result

    def StatisticByWeek(self, date, malop):
        query =  ("SELECT DSHS.MaSo, DSHS.LastName, DSHS.Name, tw.Date, ts.Time, s.Name, DSDD.Status, DSDD.NhanXet "
                  "FROM (SELECT IDHSSV, IDTimeWork, Status, IDGV, NhanXet FROM DSDiemDanh) AS DSDD "
                  "JOIN (SELECT IDTimeWork, Date, IDTime, IDSubject FROM TimeWork WHERE strftime('%W', Date) = strftime('%W', '{}') AND MaLop = '{}' AND Status = 1 AND IsActived = 1) AS tw ON DSDD.IDTimeWork = tw.IDTimeWork "
                  "JOIN (SELECT MaLop, MaSo, LastName, Name, ID FROM HSSVGV WHERE MaLop = '{}') AS DSHS ON DSHS.ID = DSDD.IDHSSV "
                  "JOIN TimeSubject AS ts ON ts.IDTime = tw.IDTime "
                  "JOIN (SELECT * FROM Subject) AS s ON s.IDSubject = tw.IDSubject "
                  "ORDER BY tw.Date, tw.IDTime").format(date, malop, malop)

        records = Provider.ExecuteQuery(query)

        if records == -1: return -1 #lỗi khi query 
        if len(records) == 0: return None #rỗng

        return records  

    def StatisticByWeekBySubject(self, date, malop):
        queryc = ("SELECT tw.Date, Time.Name, s.Name, COUNT(DSDD.IDHSSV) AS SLC "
                 "FROM (SELECT IDTimeWork, Date, IDTime, IDSubject FROM TimeWork WHERE strftime('%W', Date) = strftime('%W', '{}') AND MaLop = '{}' AND Status = 1 AND IsActived = 1) AS tw " 
                 "JOIN (SELECT * FROM TimeSubject) AS Time ON Time.IDTime = tw.IDTime "
                 "JOIN (SELECT * FROM Subject) AS s ON s.IDSubject = tw.IDSubject "
                 "JOIN (SELECT IDHSSV, IDTimeWork, Status FROM DSDiemDanh WHERE Status = 'c') AS DSDD ON DSDD.IDTimeWork = tw.IDTimeWork "
                 "GROUP BY tw.IDTimeWork "
                 "ORDER BY tw.Date, tw.IDTime").format(date, malop)

        recordsc = Provider.ExecuteQuery(queryc)

        queryv = ("SELECT tw.Date, Time.Name, s.Name, COUNT(DSDD.IDHSSV) AS SLV "
                 "FROM (SELECT IDTimeWork, Date, IDTime, IDSubject FROM TimeWork WHERE strftime('%W', Date) = strftime('%W', '{}') AND MaLop = '{}' AND Status = 1 AND IsActived = 1) AS tw " 
                 "JOIN (SELECT * FROM TimeSubject) AS Time ON Time.IDTime = tw.IDTime "
                 "JOIN (SELECT * FROM Subject) AS s ON s.IDSubject = tw.IDSubject "
                 "JOIN (SELECT IDHSSV, IDTimeWork, Status FROM DSDiemDanh WHERE Status = 'v') AS DSDD ON DSDD.IDTimeWork = tw.IDTimeWork "
                 "GROUP BY tw.IDTimeWork "
                 "ORDER BY tw.Date, tw.IDTime").format(date, malop)

        recordsv = Provider.ExecuteQuery(queryv)

        if (recordsv or recordsc) == -1: return -1 #lỗi khi query 
        if (len(recordsc) or len(recordsv)) == 0: return None #rỗng

        recordsc = self.CheckElements(recordsc)
        recordsv = self.CheckElements(recordsv)

        result = self.AddToList(recordsc, recordsv)

        return result 

    def StatisticByWeekByStudent(self, date, malop):
        queryc = ("SELECT DSHS.MaSo, DSHS.LastName, DSHS.Name, s.Name, COUNT(DSDD.IDHSSV) AS SLC "
                 "FROM (SELECT IDTimeWork, IDTime, IDSubject FROM TimeWork WHERE strftime('%W', Date) = strftime('%W', '{}') AND MaLop = '{}' AND Status = 1 AND IsActived = 1) as tw "
                 "JOIN (SELECT * FROM TimeSubject) AS Time ON Time.IDTime = tw.IDTime "
                 "JOIN (SELECT * FROM Subject) AS s ON s.IDSubject = tw.IDSubject "
                 "JOIN (SELECT IDDiemDanh, IDHSSV, IDTimeWork, Status FROM DSDiemDanh WHERE Status = 'c') AS DSDD ON tw.IDTimeWork = DSDD.IDTimeWork "
                 "JOIN (SELECT ID, MaSo, LastName, Name FROM HSSVGV WHERE MaLop = '{}') AS DSHS ON DSDD.IDHSSV = DSHS.ID "
                 "GROUP BY DSHS.ID, tw.IDSubject "
                 "ORDER BY DSHS.MaSo, tw.IDSubject").format(date, malop, malop)

        recordsc = Provider.ExecuteQuery(queryc)

        queryv = ("SELECT DSHS.MaSo, DSHS.LastName, DSHS.Name, s.Name, COUNT(DSDD.IDHSSV) AS SLC "
                 "FROM (SELECT IDTimeWork, IDTime, IDSubject FROM TimeWork WHERE strftime('%W', Date) = strftime('%W', '{}') AND MaLop = '{}' AND Status = 1 AND IsActived = 1) as tw "
                 "JOIN (SELECT * FROM TimeSubject) AS Time ON Time.IDTime = tw.IDTime "
                 "JOIN (SELECT * FROM Subject) AS s ON s.IDSubject = tw.IDSubject "
                 "JOIN (SELECT IDDiemDanh, IDHSSV, IDTimeWork, Status FROM DSDiemDanh WHERE Status = 'v') AS DSDD ON tw.IDTimeWork = DSDD.IDTimeWork "
                 "JOIN (SELECT ID, MaSo, LastName, Name FROM HSSVGV WHERE MaLop = '{}') AS DSHS ON DSDD.IDHSSV = DSHS.ID "
                 "GROUP BY DSHS.ID, tw.IDSubject "
                 "ORDER BY DSHS.MaSo, tw.IDSubject").format(date, malop, malop)

        recordsv = Provider.ExecuteQuery(queryv)

        if (recordsv or recordsc) == -1: return -1 #lỗi khi query 
        if (len(recordsc) or len(recordsv)) == 0: return None #rỗng

        recordsc = self.CheckElements_1(recordsc)
        recordsv = self.CheckElements_1(recordsv)

        result = self.AddToList_1(recordsc, recordsv)

        return result

    def StatisticByMonth(self, date, malop):
        query =  ("SELECT DSHS.MaSo, DSHS.LastName, DSHS.Name, tw.Date, ts.Time, s.Name, DSDD.Status, DSDD.NhanXet "
                  "FROM (SELECT IDHSSV, IDTimeWork, Status, IDGV, NhanXet FROM DSDiemDanh) AS DSDD "
                  "JOIN (SELECT IDTimeWork, Date, IDTIme, IDSubject FROM TimeWork WHERE strftime('%m', Date) = strftime('%m', '{}') AND MaLop = '{}' AND Status = 1 AND IsActived = 1) AS tw ON DSDD.IDTimeWork = tw.IDTimeWork "
                  "JOIN (SELECT MaLop, MaSo, LastName, Name, ID FROM HSSVGV WHERE MaLop = '{}') AS DSHS ON DSHS.ID = DSDD.IDHSSV "
                  "JOIN TimeSubject AS ts ON ts.IDTime = tw.IDTime "
                  "JOIN (SELECT * FROM Subject) AS s ON s.IDSubject = tw.IDSubject "
                  "ORDER BY tw.Date, tw.IDTime").format(date, malop, malop)

        records = Provider.ExecuteQuery(query)

        if records == -1: return -1 #lỗi khi query 
        if len(records) == 0: return None #rỗng

        return records  

    def StatisticByMonthBySubject(self, date, malop):
        queryc = ("SELECT tw.Date, Time.Name, s.Name, COUNT(DSDD.IDHSSV) AS SLC "
                 "FROM (SELECT IDTimeWork, Date, IDTime, IDSubject FROM TimeWork WHERE strftime('%m', Date) = strftime('%m', '{}') AND MaLop = '{}' AND Status = 1 AND IsActived = 1) AS tw " 
                 "JOIN (SELECT * FROM TimeSubject) AS Time ON Time.IDTime = tw.IDTime "
                 "JOIN (SELECT * FROM Subject) AS s ON s.IDSubject = tw.IDSubject "
                 "JOIN (SELECT IDHSSV, IDTimeWork, Status FROM DSDiemDanh WHERE Status = 'c') AS DSDD ON DSDD.IDTimeWork = tw.IDTimeWork "
                 "GROUP BY tw.IDTimeWork "
                 "ORDER BY tw.Date, tw.IDTime").format(date, malop)

        recordsc = Provider.ExecuteQuery(queryc)

        queryv = ("SELECT tw.Date, Time.Name, s.Name, COUNT(DSDD.IDHSSV) AS SLV "
                 "FROM (SELECT IDTimeWork, Date, IDTime, IDSubject FROM TimeWork WHERE strftime('%m', Date) = strftime('%m', '{}') AND MaLop = '{}' AND Status = 1 AND IsActived = 1) AS tw " 
                 "JOIN (SELECT * FROM TimeSubject) AS Time ON Time.IDTime = tw.IDTime "
                 "JOIN (SELECT * FROM Subject) AS s ON s.IDSubject = tw.IDSubject "
                 "JOIN (SELECT IDHSSV, IDTimeWork, Status FROM DSDiemDanh WHERE Status = 'v') AS DSDD ON DSDD.IDTimeWork = tw.IDTimeWork "
                 "GROUP BY tw.IDTimeWork "
                 "ORDER BY tw.Date, tw.IDTime").format(date, malop)

        recordsv = Provider.ExecuteQuery(queryv)

        if (recordsv or recordsc) == -1: return -1 #lỗi khi query 
        if (len(recordsc) or len(recordsv)) == 0: return None #rỗng

        recordsc = self.CheckElements(recordsc)
        recordsv = self.CheckElements(recordsv)

        result = self.AddToList(recordsc, recordsv)

        return result 

    def StatisticByMonthByStudent(self, date, malop):                
        queryc = ("SELECT DSHS.MaSo, DSHS.LastName, DSHS.Name, s.Name, COUNT(DSDD.IDHSSV) AS SLC "
                 "FROM (SELECT IDTimeWork, IDTime, IDSubject FROM TimeWork WHERE strftime('%m', Date) = strftime('%m', '{}') AND MaLop = '{}' AND Status = 1 AND IsActived = 1) as tw "
                 "JOIN (SELECT * FROM TimeSubject) AS Time ON Time.IDTime = tw.IDTime "
                 "JOIN (SELECT * FROM Subject) AS s ON s.IDSubject = tw.IDSubject "
                 "JOIN (SELECT IDDiemDanh, IDHSSV, IDTimeWork, Status FROM DSDiemDanh WHERE Status = 'c') AS DSDD ON tw.IDTimeWork = DSDD.IDTimeWork "
                 "JOIN (SELECT ID, MaSo, LastName, Name FROM HSSVGV WHERE MaLop = '{}') AS DSHS ON DSDD.IDHSSV = DSHS.ID "
                 "GROUP BY DSHS.ID, tw.IDSubject "
                 "ORDER BY DSHS.MaSo, tw.IDSubject").format(date, malop, malop)

        recordsc = Provider.ExecuteQuery(queryc)

        queryv = ("SELECT DSHS.MaSo, DSHS.LastName, DSHS.Name, s.Name, COUNT(DSDD.IDHSSV) AS SLC "
                 "FROM (SELECT IDTimeWork, IDTime, IDSubject FROM TimeWork WHERE strftime('%m', Date) = strftime('%m', '{}') AND MaLop = '{}' AND Status = 1 AND IsActived = 1) as tw "
                 "JOIN (SELECT * FROM TimeSubject) AS Time ON Time.IDTime = tw.IDTime "
                 "JOIN (SELECT * FROM Subject) AS s ON s.IDSubject = tw.IDSubject "
                 "JOIN (SELECT IDDiemDanh, IDHSSV, IDTimeWork, Status FROM DSDiemDanh WHERE Status = 'v') AS DSDD ON tw.IDTimeWork = DSDD.IDTimeWork "
                 "JOIN (SELECT ID, MaSo, LastName, Name FROM HSSVGV WHERE MaLop = '{}') AS DSHS ON DSDD.IDHSSV = DSHS.ID "
                 "GROUP BY DSHS.ID, tw.IDSubject "
                 "ORDER BY DSHS.MaSo, tw.IDSubject").format(date, malop, malop)

        recordsv = Provider.ExecuteQuery(queryv)

        if (recordsv or recordsc) == -1: return -1 #lỗi khi query 
        if (len(recordsc) or len(recordsv)) == 0: return None #rỗng

        recordsc = self.CheckElements_1(recordsc)
        recordsv = self.CheckElements_1(recordsv)

        result = self.AddToList_1(recordsc, recordsv)

        return result

    def DSHocSinhChuaDiemDanh(self, idtimework, malop): 
        query = ("SELECT ID "
                 "FROM HSSVGV "
                 "WHERE MaLop = '{}' AND Type = 1 AND IsActived = 1 "
                 "EXCEPT "
                 "SELECT IDHSSV "
                 "FROM DSDiemDanh "
                 "WHERE IDTimeWork = {}").format(malop, idtimework)

        records = Provider.ExecuteQuery(query)

        if records == -1: return -1 #lỗi khi query 
        if len(records) == 0: return None #rỗng

        return records

    def CheckMaHocSinh_DD(self, idtimework, idhssv):
        query = "SELECT * FROM DSDiemDanh WHERE IDHSSV = {} and IDTimeWork = {}".format(idhssv, idtimework)

        records = Provider.ExecuteQuery(query)

        if records == -1: return -1 #lỗi khi query 
        if len(records) == 0: return False #rỗng

        return True

    def InsertHocSinh_DD(self, idhssv, idtimework, idgv, status, imagepath, image3x4):
        query = "INSERT INTO DSDiemDanh (IDHSSV, IDTimeWork, IDGV, Status, Image, Image3x4) VALUES ('{}', {}, {},'{}', '{}', '{}')".format(idhssv, idtimework, idgv, status, imagepath, image3x4)    
        msg = Provider.ExecuteNonQuery(query)
        return msg

    #GV - Diem Danh
    def GV_UpdateDanhSachDiemDanh(self, idhssv, idtimework, status, nhanxet):
        query="UPDATE DSDiemDanh SET Status = '{}', NhanXet = '{}' WHERE IDHSSV = {} AND IDTimeWork = {}".format(status, nhanxet, idhssv, idtimework) 
        msg = Provider.ExecuteNonQuery(query)
        return msg
