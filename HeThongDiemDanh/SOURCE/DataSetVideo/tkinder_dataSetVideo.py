from tkinter import *
from tkinter import ttk
from tkinter import messagebox 

import os, sys
from os.path import dirname, join, abspath

import cv2
import torch
import numpy as np
from facenet_pytorch import MTCNN

path_root = os.path.dirname(os.path.abspath(__file__))

def resize(img, scale):
    '''
    Resize img
    '''
    width = int(img.shape[1] * scale)
    height = int(img.shape[0] * scale)
    return cv2.resize(img, (width, height), interpolation=cv2.INTER_AREA)

def main(path, name_main):
    try:
        if not os.path.exists(path_root + path):
            return "Đường dẫn không tồn tại"

        stream_path = path_root + path
        name = name_main

        stream = cv2.VideoCapture(stream_path)
        stream_len = 600

        device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')

        print(stream_len)
        print('device: {}'.format(device))

        _, frame = stream.read()
        h, w = frame.shape[:2]

        mtcnn = MTCNN(image_size=160,
                    factor=0.6,
                    keep_all=False,
                    margin=27,
                    device=device,
                    thresholds=[0.6, 0.7, 0.87],
                    post_process=False)

        skip_frame = 3
        skip_count = 0

        if not os.path.isdir(path_root + "/DataSet"):
            os.mkdir(path_root + "/DataSet")

        if not os.path.isdir(path_root + f"/DataSet/{name}"):
            os.mkdir(path_root + f"/DataSet/{name}")
        
        for c in range(stream_len):
            ok, frame = stream.read()

            if not ok:
                break

            frame = resize(frame, 1)
            rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            
            try:
                if skip_count == 0:
                    boxes, probs = mtcnn.detect(rgb)
                    faces_tensor = mtcnn(rgb, save_path= path_root + f'/DataSet/{name}/{c}.jpg')

            except Exception as e: 
                print(str(e))
                pass
            
            skip_count += 1
            if skip_count > skip_frame:
                skip_count = 0

            frame = resize(frame, 0.3)
            cv2.imshow('image', frame)

            if cv2.waitKey(1) == ord('q'):
                break

        stream.release()
        cv2.destroyAllWindows()

        return "Thu thập thành công"

    except Exception as e:
        return "Lỗi: " + str(e)

def center(win):
    """
    centers a tkinter window
    :param win: the main window or Toplevel window to center
    """
    win.update_idletasks()
    width = win.winfo_width()
    frm_width = win.winfo_rootx() - win.winfo_x()
    win_width = width + 2 * frm_width
    height = win.winfo_height()
    titlebar_height = win.winfo_rooty() - win.winfo_y()
    win_height = height + titlebar_height + frm_width
    x = win.winfo_screenwidth() // 2 - win_width // 2
    y = win.winfo_screenheight() // 2 - win_height // 2
    win.deiconify()
    return x, y

root = Tk()
x, y = center(root)
path = StringVar(root, "/Video/1.mp4")
name = StringVar(root, "Aaron Eckhart")

def StartCollect():
    if path.get() == "" or name.get() == "":
        messagebox.showwarning("Thông báo", "Hãy nhập đầy đủ thông tin !!!")
        exit
    else:
        messagebox.showinfo("Thông báo", main(path.get(), name.get())) 

root.title("THU THẬP ẢNH")
root.geometry("500x200+{}+{}".format(x, y))

lblTitle = Label(root, text = "Phân hệ thu thập ảnh", font = ("Times New Roman", 13))
lblTitle.grid(row = 0, column = 1, ipadx = 5, ipady = 5)

lblMaLop = Label(root, text="Đường dẫn video", font = ("Times New Roman", 13), width = 13) 
lblMaLop.grid(row = 1, column = 0, padx = 5, pady = 5, ipadx = 5, ipady = 5)
lblSoLuong = Label(root, text="Tên", font = ("Times New Roman", 13), width = 13) 
lblSoLuong.grid(row = 2, column = 0, padx = 5, pady = 5, ipadx = 5, ipady = 5)

#muốn thay đổi height thì phải chỉnh font size
txtMaLop = Entry(root, width = 30, font = ("Times New Roman", 13), textvariable = path)
txtMaLop.grid(row = 1, column = 1, padx = 10, pady = 10, ipadx = 5, ipady = 5)
txtSoLuong = Entry(root, width = 30, font = ("Times New Roman", 13), textvariable = name)
txtSoLuong.grid(row = 2, column = 1, padx = 10, pady = 10, ipadx = 5, ipady = 5)

btnTraining = Button(root, text="Bắt đầu", font = ("Times New Roman", 13), command = StartCollect)
btnTraining.grid(row = 3, column = 1, padx = 10, pady = 10, ipadx = 5, ipady = 5, sticky = "W")

btnThoat = Button(root, text="Thoát", font = ("Times New Roman", 13), command = root.destroy)
btnThoat.grid(row = 3, column = 1, padx = 10, pady = 10, ipadx = 5, ipady = 5, sticky = "E")

root.mainloop()
