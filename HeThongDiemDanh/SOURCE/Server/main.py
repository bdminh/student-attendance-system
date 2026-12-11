import schedule
import threading
from datetime import date
import time
import tensorflow as tf
import sys

from myapp.Core.arguments import args

from myapp.init import app
from myapp.Controller.Admin_main_Camera import *
from myapp.Controller.Admin_main_TimeWork import *
from myapp.Controller.Admin_main_TaiKhoanHS import *
from myapp.Controller.GV_HSSV import *
from myapp.Controller.GV_DiemDanh import *
from myapp.Controller.GV_StatisticByDay import *
from myapp.Controller.GV_StatisticByWeek import *
from myapp.Controller.GV_StatisticByMonth import *
from myapp.Controller.HSSV import *
from myapp.Controller.Login import *

from myapp.Model.TimeWork import TimeWork

for gpu in tf.config.experimental.list_physical_devices("GPU"):
    try:
        tf.config.experimental.set_memory_growth(gpu, True)
        tf.config.experimental.set_virtual_device_configuration(gpu, [tf.config.experimental.VirtualDeviceConfiguration(memory_limit = 2048)])
    except:
        pass 
    
def GetHours():
    query = "SELECT IDTime, Time FROM TimeSubject"
    records = Provider.ExecuteQuery(query)

    if records == -1: return -1 #lỗi khi query
    if len(records) == 0: return None

    return records

#Get Ngày giờ của cam nào sẽ hoạt động
def GetGLVByHour(day, idhour):
    query = ("SELECT c.IDCamera, c.Username, c.Password, c.IP, tw.IDTimeWork "
             "FROM (SELECT IDTimeWork, IDCamera, Date, IDTime FROM TimeWork WHERE Date = '{}' AND IDTime = {} AND IsActived = 1 AND Status = 0) AS tw "
             "JOIN TimeSubject ts ON ts.IDTime = tw.IDTime "
             "JOIN Camera c ON c.IDCamera = tw.IDCamera "
             "WHERE c.IsActived = 1").format(day, idhour)
    
    records = Provider.ExecuteQuery(query)

    if records == -1: return -1 #lỗi khi query
    if len(records) == 0: return None

    return records

def DiemDanh(hour):
    today = date.today()
    d = today.strftime("%Y-%m-%d")
    infor = GetGLVByHour(d, hour[0])

    threads = []

    if infor is not None:
        for i in infor:
            thread = CDiemDanh(i[0], i[1], i[2], i[3], i[4], 0, d, hour[0], hour[1])
            threads.append(thread)

        for thread in threads:
            TimeWork.Instance().GV_UpdateStatus(i[4])
            thread.start()

def Schedule_Run():
    hours = GetHours()

    for hour in hours:
        schedule.every().day.at(hour[1]).do(DiemDanh, hour)
        #schedule.every().day.at("22:44:00").do(DiemDanh, hour)

    while True:
        schedule.run_pending()
        time.sleep(1)
  
if __name__ == '__main__':
    sched_thread = threading.Thread(target = Schedule_Run)
    sched_thread.start()

	# start the flask app
    app.run(host = args.host, port = args.port, debug = True, threaded = True, use_reloader = False)




