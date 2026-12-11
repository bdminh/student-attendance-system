import os

from os.path import dirname
from os.path import join
from os.path import abspath

import sys
sys.path.insert(0, abspath(join(dirname(__file__), '..')))

from flask import flash
from flask import request
from flask import session
from flask import jsonify
from flask import send_file
from werkzeug.utils import secure_filename

from openpyxl import Workbook
from openpyxl.styles import PatternFill
from openpyxl.styles import Border
from openpyxl.styles import Side
from openpyxl.styles import Alignment
from openpyxl.styles import Protection
from openpyxl.styles import Font

from datetime import datetime, timedelta
import calendar

import json

from myapp.Controller.StatusCode import Response
from myapp.Model.DSDiemDanh import DSDD
from myapp.Model.TimeWork import TimeWork
from myapp.init import app, path_root 

class CGVStatisticByMonth():
    instance = None

    #Singleton
    def Instance():
        if CGVStatisticByMonth.instance is None:
            CGVStatisticByMonth.instance = CGVStatisticByMonth()

        return CGVStatisticByMonth.instance

            #init object excel
    #excel tính từ 1
    wb = Workbook()
    ws = wb.active

    #Định dạng excel
    header = Alignment(horizontal = 'center', vertical = 'center', text_rotation = 0, wrap_text = False, shrink_to_fit = True, indent = 0)
    alignment = Alignment(horizontal = 'center', vertical = 'bottom', text_rotation = 0, wrap_text = False, shrink_to_fit = True, indent = 0)
    border_type = Side(border_style = "thin", color = 'FF000000')
    border = Border(left = border_type, right = border_type, top = border_type, bottom = border_type, diagonal = border_type, diagonal_direction = 0, outline = border_type, vertical = border_type, horizontal = border_type)
    font_header = Font(name = 'Times New Roman', size = 11, bold = True, italic = False, vertAlign = None, underline = 'none', strike = False, color = 'FF000000')
    font_body = Font(name = 'Times New Roman', size = 11, bold = False, italic = False, vertAlign = None, underline = 'none', strike = False, color = 'FF000000')

    def Header_Init(self):
        Header = ['STT', 'Mã số', 'Họ và chữ lót', 'Tên']
            
        self.ws.merge_cells('B2:B3') #STT
        self.ws.merge_cells('C2:C3') #MS
        self.ws.merge_cells('D2:D3') #ChuLot
        self.ws.merge_cells('E2:E3') #Ten
            
        #Thêm phần tử có sẵn
        for i in range(4):
            self.ws.cell(row = 2, column = i + 2, value = Header[i])

            #định dạng 
            self.ws.cell(row = 2, column = i + 2).alignment = self.header
            self.ws.cell(row = 2, column = i + 2).font = self.font_header
            self.ws.cell(row = 2, column = i + 2).border = self.border
            self.ws.cell(row = 3, column = i + 2).border = self.border

    def Header_Body(self, ColumnTheoNgay, Ngay, CacTietHoc, TongSoTietHocTrongNgay):
        #Thêm các tiết có trong ngày
        for i in range(TongSoTietHocTrongNgay):
            self.ws.cell(row = 3, column = i + ColumnTheoNgay, value = CacTietHoc[i][0] + " - " + CacTietHoc[i][1])
            self.ws.cell(row = 3, column = i + ColumnTheoNgay).font = self.font_header
            self.ws.cell(row = 3, column = i + ColumnTheoNgay).alignment = self.alignment
            self.ws.cell(row = 3, column = i + ColumnTheoNgay).border = self.border

            #Xét lần cuối để thêm ngày 
            if i == TongSoTietHocTrongNgay - 1:
                self.ws.merge_cells(start_row = 2, start_column = ColumnTheoNgay, end_row = 2, end_column = ColumnTheoNgay + TongSoTietHocTrongNgay - 1)
                self.ws.cell(row = 2, column = ColumnTheoNgay, value = Ngay)
                self.ws.cell(row = 2, column = ColumnTheoNgay).alignment = self.alignment
                self.ws.cell(row = 2, column = ColumnTheoNgay).font = self.font_header
                    
                #kẻ viền
                for j in range(TongSoTietHocTrongNgay):
                    self.ws.cell(row = 2, column = ColumnTheoNgay + j).border = self.border

    def Header_TongSo(self, MaxColumn):
        #Thêm tổng số
        self.ws.merge_cells(start_row = 2, start_column = 5 + MaxColumn + 1, end_row = 2, end_column = 5 + MaxColumn + 4)
        self.ws.cell(row = 2, column = 5 + MaxColumn + 1, value = "Tổng số buổi")
        self.ws.cell(row = 2, column = 5 + MaxColumn + 1).alignment = self.alignment
        self.ws.cell(row = 2, column = 5 + MaxColumn + 1).font = self.font_header
            
        for i in range(4):
            self.ws.cell(row = 2, column = 5 + MaxColumn + 1 + i).border = self.border

        ThongSo = ["Có mặt", "%", "Vắng mặt", "%"]

        #Thêm có có mặt %, vắng mặt %
        for i in range(4):
            #ws.merge_cells(start_row = 3, start_column = 5 + MaxColumn + i + 1, end_row = 3, end_column = 5 + MaxColumn + i + 1)
            self.ws.cell(row = 3, column = 6 + MaxColumn + i, value = ThongSo[i])
            self.ws.cell(row = 3, column = 6 + MaxColumn + i).font = self.font_header
            self.ws.cell(row = 3, column = 6 + MaxColumn + i).alignment = self.alignment
            self.ws.cell(row = 3, column = 6 + MaxColumn + i).border = self.border

    def Body_Init(self, DSDiemDanh, Lop):
        i = 0

        for record in DSDiemDanh:
            #đánh STT
            self.ws.cell(row = i + 4, column = 2, value = i + 1)
            self.ws.cell(row = i + 4, column = 2).font = self.font_header
            self.ws.cell(row = i + 4, column = 2).alignment = self.alignment
            self.ws.cell(row = i + 4, column = 2).border = self.border

            #ID, ChuLot, Ten
            for j in range(3):
                if j == 0: #thêm lớp vào trước mã số
                    self.ws.cell(row = i + 4, column = j + 3, value = Lop + record[j])
                else:
                    self.ws.cell(row = i + 4, column = j + 3, value = record[j])

                self.ws.cell(row = i + 4, column = j + 3).font = self.font_body
                self.ws.cell(row = i + 4, column = j + 3).border = self.border

            i = i + 1
            
    def Body_Body(self, ColumnTheoNgay, DSDiemDanh):
        i = 0

        for record in DSDiemDanh:
            EndCloumn = len(record)

            for j in range(3, EndCloumn, 1):
                self.ws.cell(row = i + 4, column = ColumnTheoNgay + j - 3, value = record[j])
                self.ws.cell(row = i + 4, column = ColumnTheoNgay + j - 3).font = self.font_body
                self.ws.cell(row = i + 4, column = ColumnTheoNgay + j - 3).alignment = self.alignment
                self.ws.cell(row = i + 4, column = ColumnTheoNgay + j - 3).border = self.border 

            i = i + 1

    def Body_TongSo(self, array, DSDiemDanhHS):
        index = 0

        for i in DSDiemDanhHS:
            Sum = 0 # Có mặt
            LenOfRecord = len(i)
                
            for j in range(3, LenOfRecord, 1):
                if i[j] == 'c':
                    Sum = Sum + 1 #Theo ngày
                
            array[index] = array[index] + Sum

            index = index + 1

    def CheckValue(self, value):
        if value is None: return 0
        return value

    def Body_TongSo_Output(self, MaxColumn, array, ListStudentBySubject):
        #output
        index = 0
        SoHocSinh = len(array)

        for i in range(SoHocSinh):
            #Có mặt
            self.ws.cell(row = 4 + index, column = 5 + MaxColumn + 1, value = array[i])
            self.ws.cell(row = 4 + index, column = 5 + MaxColumn + 1).font = self.font_header
            self.ws.cell(row = 4 + index, column = 5 + MaxColumn + 1).alignment = self.alignment
            self.ws.cell(row = 4 + index, column = 5 + MaxColumn + 1).border = self.border

            # % có mặt
            self.ws.cell(row = 4 + index, column = 5 + MaxColumn + 2, value = round(array[i] / MaxColumn * 100, 2))
            self.ws.cell(row = 4 + index, column = 5 + MaxColumn + 2).font = self.font_header
            self.ws.cell(row = 4 + index, column = 5 + MaxColumn + 2).alignment = self.alignment
            self.ws.cell(row = 4 + index, column = 5 + MaxColumn + 2).border = self.border
                    
            #Vắng mặt
            self.ws.cell(row = 4 + index, column = 5 + MaxColumn + 3, value = MaxColumn - array[i])
            self.ws.cell(row = 4 + index, column = 5 + MaxColumn + 3).font = self.font_header
            self.ws.cell(row = 4 + index, column = 5 + MaxColumn + 3).alignment = self.alignment
            self.ws.cell(row = 4 + index, column = 5 + MaxColumn + 3).border = self.border

            # % Vắng mặt
            self.ws.cell(row = 4 + index, column = 5 + MaxColumn + 4, value = round(100 - (array[i] / MaxColumn * 100), 2))
            self.ws.cell(row = 4 + index, column = 5 + MaxColumn + 4).font = self.font_header
            self.ws.cell(row = 4 + index, column = 5 + MaxColumn + 4).alignment = self.alignment
            self.ws.cell(row = 4 + index, column = 5 + MaxColumn + 4).border = self.border

            index = index + 1
            
        index = 0
        SoMonHoc = int(len(ListStudentBySubject) / SoHocSinh)

        #merge cell
        for i in range(0, SoMonHoc + SoMonHoc, 2):
            self.ws.merge_cells(start_row = 2, start_column = 5 + MaxColumn + 4 + 1 + i, end_row = 2, end_column = 5 + MaxColumn + 4 + 2 + i)

            self.ws.cell(row = 2, column = 5 + MaxColumn + 4 + 1 + i, value = ListStudentBySubject[int(i / 2)][3])
            self.ws.cell(row = 2, column = 5 + MaxColumn + 4 + 1 + i).font = self.font_header
            self.ws.cell(row = 2, column = 5 + MaxColumn + 4 + 1 + i).alignment = self.alignment
            self.ws.cell(row = 2, column = 5 + MaxColumn + 4 + 1 + i).border = self.border

            self.ws.cell(row = 2, column = 5 + MaxColumn + 4 + 2 + i).font = self.font_header
            self.ws.cell(row = 2, column = 5 + MaxColumn + 4 + 2 + i).alignment = self.alignment
            self.ws.cell(row = 2, column = 5 + MaxColumn + 4 + 2 + i).border = self.border

        #Xuất label
        for i in range(0, SoMonHoc + SoMonHoc, 2): #đã sort theo id đảm bảo đúng thứ tự
            self.ws.cell(row = 3, column = 5 + MaxColumn + 4 + 1 + i, value = "Có mặt")
            self.ws.cell(row = 3, column = 5 + MaxColumn + 4 + 1 + i).font = self.font_header
            self.ws.cell(row = 3, column = 5 + MaxColumn + 4 + 1 + i).alignment = self.alignment
            self.ws.cell(row = 3, column = 5 + MaxColumn + 4 + 1 + i).border = self.border
            
            self.ws.cell(row = 3, column = 5 + MaxColumn + 4 + 2 + i, value = "Vắng mặt")
            self.ws.cell(row = 3, column = 5 + MaxColumn + 4 + 2 + i).font = self.font_header
            self.ws.cell(row = 3, column = 5 + MaxColumn + 4 + 2 + i).alignment = self.alignment
            self.ws.cell(row = 3, column = 5 + MaxColumn + 4 + 2 + i).border = self.border
        
        step_Column = 0

        for i in range(0, len(ListStudentBySubject), 1):
            if i % SoMonHoc == 0 and i > 0: #xét xem đủ môn hay chưa
                index = index + 1
                step_Column = 0

            self.ws.cell(row = 4 + index, column = 5 + MaxColumn + 4 + 1 + step_Column, value = self.CheckValue(ListStudentBySubject[i][4])) # SL có mặt
            self.ws.cell(row = 4 + index, column = 5 + MaxColumn + 4 + 1 + step_Column).font = self.font_header
            self.ws.cell(row = 4 + index, column = 5 + MaxColumn + 4 + 1 + step_Column).alignment = self.alignment
            self.ws.cell(row = 4 + index, column = 5 + MaxColumn + 4 + 1 + step_Column).border = self.border

            self.ws.cell(row = 4 + index, column = 5 + MaxColumn + 4 + 2 + step_Column, value = self.CheckValue(ListStudentBySubject[i][5])) # SL vắng mặt
            self.ws.cell(row = 4 + index, column = 5 + MaxColumn + 4 + 2 + step_Column).font = self.font_header
            self.ws.cell(row = 4 + index, column = 5 + MaxColumn + 4 + 2 + step_Column).alignment = self.alignment
            self.ws.cell(row = 4 + index, column = 5 + MaxColumn + 4 + 2 + step_Column).border = self.border

            step_Column = step_Column + 2

    def Footer_TongSo_Init(self, CheckArrayOfFooter_TongSo, TongSoTietHoc, TongSoCoMatTrongCacTiet, TongSoVangMatTrongCacTiet):
        #init số tiết trong ngày để tính
        #mỗi ngày 1 function này
        if not CheckArrayOfFooter_TongSo:
            for i in range(TongSoTietHoc):
                TongSoCoMatTrongCacTiet.append(0)
                TongSoVangMatTrongCacTiet.append(0)

    def Footer_TongSo_Body(self, TongSoTietHoc, TongSoCoMatTrongCacTiet, TongSoVangMatTrongCacTiet, DSDiemDanhHS):
        TongSoHS = len(DSDiemDanhHS)
            
        for i in DSDiemDanhHS: 
            LenOfRecord = len(i)
            for j in range(3, LenOfRecord, 1):
                if i[j] == 'c':
                    #Theo tiết
                    TongSoCoMatTrongCacTiet[j - 3] = TongSoCoMatTrongCacTiet[j - 3] + 1
            
        for i in range(TongSoTietHoc):
            TongSoVangMatTrongCacTiet[i] = TongSoHS - TongSoCoMatTrongCacTiet[i]

    def Footer_TongSo_Output(self, TongSoTietHoc, ColumnTheoNgay, MaxRow, TongSoCoMatTrongCacTiet, TongSoVangMatTrongCacTiet):    
        #output
        for i in range(TongSoTietHoc):
            self.ws.cell(row = 4 + MaxRow, column = ColumnTheoNgay + i, value = TongSoCoMatTrongCacTiet[i])
            self.ws.cell(row = 4 + MaxRow, column = ColumnTheoNgay + i).font = self.font_header
            self.ws.cell(row = 4 + MaxRow, column = ColumnTheoNgay + i).alignment = self.alignment
            self.ws.cell(row = 4 + MaxRow, column = ColumnTheoNgay + i).border = self.border

            self.ws.cell(row = 4 + MaxRow + 1, column = ColumnTheoNgay + i, value = TongSoVangMatTrongCacTiet[i])
            self.ws.cell(row = 4 + MaxRow + 1, column = ColumnTheoNgay + i).font = self.font_header
            self.ws.cell(row = 4 + MaxRow + 1, column = ColumnTheoNgay + i).alignment = self.alignment
            self.ws.cell(row = 4 + MaxRow + 1, column = ColumnTheoNgay + i).border = self.border

    def Footer_TongSo(self, CheckArrayOfFooter_TongSo, TongSoTietHoc, DSDiemDanhHS, ColumnTheoNgay, MaxRow):
        #Các phần tử tương đương 1 tiết trong ngày của lớp
        TongSoVangMatTrongCacTiet = []
        TongSoCoMatTrongCacTiet = []
        self.Footer_TongSo_Init(CheckArrayOfFooter_TongSo, TongSoTietHoc, TongSoCoMatTrongCacTiet, TongSoVangMatTrongCacTiet)
        self.Footer_TongSo_Body(TongSoTietHoc, TongSoCoMatTrongCacTiet, TongSoVangMatTrongCacTiet, DSDiemDanhHS)
        self.Footer_TongSo_Output(TongSoTietHoc, ColumnTheoNgay, MaxRow, TongSoCoMatTrongCacTiet, TongSoVangMatTrongCacTiet)

    def Footer_Init(self, MaxRow):
        Footer = ['Tổng số', 'Có mặt', 'Vắng mặt']
            
        self.ws.merge_cells('B{}:C{}'.format(MaxRow + 4, MaxRow + 5)) #Tổng số
        self.ws.merge_cells('D{}:E{}'.format(MaxRow + 5, MaxRow + 5)) #Có mặt
        self.ws.merge_cells('D{}:E{}'.format(MaxRow + 4, MaxRow + 4)) #Vắng mặt

        self.ws.cell(row = MaxRow + 4, column = 2, value = Footer[0])
        self.ws.cell(row = MaxRow + 4, column = 2).font = self.font_header
        self.ws.cell(row = MaxRow + 4, column = 2).alignment = self.header
            
        #kẻ viền
        self.ws.cell(row = MaxRow + 4, column = 2).border = self.border
        self.ws.cell(row = MaxRow + 5, column = 2).border = self.border
        self.ws.cell(row = MaxRow + 5, column = 3).border = self.border

        self.ws.cell(row = MaxRow + 4, column = 4, value = Footer[1])
        self.ws.cell(row = MaxRow + 4, column = 4).font = self.font_header
        self.ws.cell(row = MaxRow + 4, column = 4).alignment = self.alignment
        self.ws.cell(row = MaxRow + 4, column = 4).border = self.border
        self.ws.cell(row = MaxRow + 4, column = 5).border = self.border

        self.ws.cell(row = MaxRow + 5, column = 4, value = Footer[2])
        self.ws.cell(row = MaxRow + 5, column = 4).font = self.font_header
        self.ws.cell(row = MaxRow + 5, column = 4).alignment = self.alignment
        self.ws.cell(row = MaxRow + 5, column = 4).border = self.border
        self.ws.cell(row = MaxRow + 5, column = 5).border = self.border

    def ConvertList(self, DSHSGoc, DSDiemDanhHS):
        List = []

        #DSGoc: ID, HoVaChuLot, Ten
        for i in DSHSGoc:
            l = list(i)

            #DSDiemDanhHS: DSHS.ID, DSHS.HoVaChuLot, DSHS.Ten, GLV.Ngay, GLV.Gio, DSDD.TrangThai, DSDD.GVNhanXet, DSDD.NhanXetCuaGV
            for j in DSDiemDanhHS:
                if i[0] == j[0]:
                    l.append(j[5])

            List.append(l)
            
        return List

    def XuatFileExcel(self):
        try:
            path = path_root

            #params gồm các ngày bắt đầu, ngày kết thúc, lớp
            date = request.args.get('date')
            Lop = request.args.get('malop')

            dt = datetime.strptime(date, '%Y-%m-%d')
            start = dt.replace(day = 1)
            end = dt.replace(day = calendar.monthrange(dt.year, dt.month)[1])

            data = TimeWork.Instance().GV_GetDSNgay(start.date(), end.date(), Lop)
            ListStudentBySubject = DSDD.Instance().StatisticByMonthByStudent(date, Lop) #thống kê từng môn cho học sinh

            #init Array chứa tổng số có mặt của từng hs
            array = []
            CheckArrayOfFooter_TongSo = False

            #init header
            self.Header_Init()
                        
            #xử lý tổng số và footer
            MaxColumn = 0
            MaxRow = 0
            CheckMaxRow = False #Chck MaxRow đã init chưa

            #xử lý body
            ColumnTheoNgay = 6 #index insert của footer
            RowTheoNgay = 4 #index insert của footer
                
            for record in data:
                Ngay = record[0] #Ngày
                Lop = record[1] #Lớp

                DSHSGoc = DSDD.Instance().GV_GetDSLopCanDiemDanh(Lop)
                    
                #DS đã sort theo ID, Ngày, giờ
                DSDiemDanhHS = DSDD.Instance().GV_GetDanhSachDiemDanhTheoNgay(Lop, Ngay)
                    
                #convert 
                List = self.ConvertList(DSHSGoc, DSDiemDanhHS)
                CacTietHoc = TimeWork.Instance().GV_GetDSGioLamViecTheoLop(Ngay, Lop)
                TongSoTietHoc = len(CacTietHoc) #độ dài mảng footer
                    
                MaxColumn = MaxColumn + TongSoTietHoc
                    
                if not CheckMaxRow:
                    MaxRow = MaxRow + len(List)

                    #khởi tạo giá trị mảng để cộng thêm tổng số có mặt        
                    for i in range(MaxRow):
                        array.append(0)

                    CheckMaxRow = True

                self.Header_Body(ColumnTheoNgay, Ngay, CacTietHoc, TongSoTietHoc)
                self.Body_Init(List, Lop)    
                self.Body_Body(ColumnTheoNgay, List)
                self.Body_TongSo(array, List)
                self.Footer_TongSo(CheckArrayOfFooter_TongSo, TongSoTietHoc, List, ColumnTheoNgay, MaxRow)
                ColumnTheoNgay = ColumnTheoNgay + TongSoTietHoc
                    
            self.Header_TongSo(MaxColumn)
                
            self.Body_TongSo_Output(MaxColumn, array, ListStudentBySubject)

            self.Footer_Init(MaxRow)
            self.wb.save(path + r'\Statistic\{}.xlsx'.format(Ngay))

            return send_file(path + r'\Statistic\{}.xlsx'.format(Ngay), mimetype = 'application/vnd.ms-excel')

        except Exception as error:
            print(error)
            response = Response()
            response.create(Response.NOT_FOUND)
            response.data = "Lỗi: Không thể xuất file excel"

            return jsonify(json.dumps(response.__dict__))

    def StatisticByMonth(self):
        try:
            response = Response()

            date = request.args.get('date')
            lop = request.args.get('malop')

            data = DSDD.Instance().StatisticByMonth(date, lop)
            res = []

            if data is not None:
                for record in data:
                    MaSo = record[0]
                    HoVaChuLot = record[1]
                    Ten = record[2]
                    Ngay = record[3]
                    Gio = record[4]
                    MonHoc = record[5]
                    TrangThai = record[6]
                    NhanXetCuaGV = record[7]

                    temp = {
                        'malop': lop,
                        'maso': MaSo,
                        'lastname': HoVaChuLot,
                        'name': Ten,
                        'date': Ngay,
                        'time': Gio,
                        'subject': MonHoc,
                        'status': TrangThai,
                        'nhanxet': NhanXetCuaGV,
                    }
                    res.append(temp)

            response.create(Response.SUCCESS)
            response.data = res

        except Exception as error:
            response.create(Response.NOT_FOUND)
            response.data = "Lỗi: Không thể thống kê"

        finally:
            return jsonify(json.dumps(response.__dict__))

    def StatisticByMonthBySubject(self):
        try:
            response = Response()

            date = request.args.get('date')
            lop = request.args.get('malop')

            data = DSDD.Instance().StatisticByMonthBySubject(date, lop)
            res = []

            if data is not None:
                for record in data:
                    Ngay = record[0]
                    Gio = record[1]
                    MonHoc = record[2]
                    SLC = record[3]
                    SLV = record[4]

                    temp = {
                        'date': Ngay,
                        'time': Gio,
                        'subject': MonHoc,
                        'slc': SLC,
                        'slv': SLV
                    }
                    res.append(temp)

            response.create(Response.SUCCESS)
            response.data = res

        except Exception as error:
            response.create(Response.NOT_FOUND)
            response.data = "Lỗi: Không thể thống kê"

        finally:
            return jsonify(json.dumps(response.__dict__))

    def StatisticByMonthByStudent(self):
        try:
            response = Response()

            date = request.args.get('date')
            lop = request.args.get('malop')

            data = DSDD.Instance().StatisticByMonthByStudent(date, lop)
            res = []

            if data is not None:
                for record in data:
                    MaSo = record[0]
                    HoVaChuLot = record[1]
                    Ten = record[2]
                    MonHoc = record[3]
                    SLC = record[4]
                    SLV = record[5]

                    temp = {
                        'malop': lop,
                        'maso': MaSo,
                        'lastname': HoVaChuLot,
                        'name': Ten,
                        'subject': MonHoc,
                        'slc': SLC,
                        'slv': SLV
                    }
                    res.append(temp)

            response.create(Response.SUCCESS)
            response.data = res

        except Exception as error:
            response.create(Response.NOT_FOUND)
            response.data = "Lỗi: Không thể thống kê"

        finally:
            return jsonify(json.dumps(response.__dict__))

@app.route('/api/gv/excelbymonth', methods = ['GET'])
def GV_GetFileExcelByMonth():
    if request.method == 'GET':
        return CGVStatisticByMonth.Instance().XuatFileExcel()

@app.route('/api/gv/statistic-month', methods = ['GET'])
def GV_StatisticByMonth():
    if request.method == 'GET':
        return CGVStatisticByMonth.Instance().StatisticByMonth()

@app.route('/api/gv/statistic-month-subject', methods = ['GET'])
def GV_StatisticByMonthBySubject():
    if request.method == 'GET':
        return CGVStatisticByMonth.Instance().StatisticByMonthBySubject()

@app.route('/api/gv/statistic-month-student', methods = ['GET'])
def GV_StatisticByMonthByStudent():
    if request.method == 'GET':
        return CGVStatisticByMonth.Instance().StatisticByMonthByStudent()







            