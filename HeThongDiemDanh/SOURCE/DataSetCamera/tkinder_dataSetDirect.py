from tkinter import *
from tkinter import ttk
from tkinter import messagebox

import os
import sys
from os.path import dirname, join, abspath

import os
import sys
import cv2
import torch
import numpy as np
from facenet_pytorch import MTCNN
from imutils.video import FPS
from imutils.video import VideoStream

path_root = os.path.dirname(os.path.abspath(__file__))

def resize(img, scale):
    '''
    Resize img
    '''
    width = int(img.shape[1] * scale)
    height = int(img.shape[0] * scale)
    return cv2.resize(img, (width, height), interpolation=cv2.INTER_AREA)


def main(ip_main, username_main, password_main, name_main):
    try:
        ip = ip_main
        username = username_main
        password = password_main
        name = name_main
        connection = "rtsp://{}:{}@{}/h264_stream".format(
            username, password, ip)

        fps = FPS().start()
        stream = VideoStream(connection, resolution=(1280, 720)).start()
        stream_len = 600
        device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')

        print(stream_len)
        print('device: {}'.format(device))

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
            frame = stream.read()

            if frame is None:
                # stop the timer and display FPS information
                fps.stop()
                stream.stop()
                cv2.destroyAllWindows()
                break

            frame = resize(frame, 1)
            rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

            detections = np.empty((0, 5))
            if skip_count == 0:
                boxes, probs = mtcnn.detect(rgb)
                faces_tensor = mtcnn(
                    rgb, save_path= path_root + f'/DataSet/{name}/{c}.jpg')
                if boxes is not None:
                    detections = np.concatenate(
                        (boxes, probs.reshape(-1, 1)), axis=1)

            skip_count += 1
            if skip_count > skip_frame:
                skip_count = 0

            frame = resize(frame, 0.4)
            cv2.imshow('image', frame)

            fps.update()
            cv2.waitKey(10)

            if cv2.waitKey(1) == ord('q'):
                break
	
        fps.stop()
        stream.stop()
        cv2.destroyAllWindows()

        return "Thu thập thành công"

    except Exception as e:
        fps.stop()
        stream.stop()
        cv2.destroyAllWindows()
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
    # win.geometry('{}x{}+{}+{}'.format(width, height, x, y))
    win.deiconify()
    return x, y


root = Tk()
x, y = center(root)
# root.eval('tk::PlaceWindow . center')
name = StringVar(root, "Aaron Eckhart")
ip = StringVar(root, "192.168.1.10")
username = StringVar(root, "admin")
password = StringVar(root, "admin")

def StartCollect():
    if name.get() == "":
        messagebox.showwarning("Thông báo", "Vui lòng nhập tên !!!")
        exit
    elif ip.get() == "":
        messagebox.showwarning("Thông báo", "Vui lòng nhập địa chỉ IP !!!")
        exit
    elif username.get() == "":
        messagebox.showwarning("Thông báo", "Vui lòng nhập username !!!")
        exit
    elif password.get() == "":
        messagebox.showwarning("Thông báo", "Vui lòng nhập password !!!")
        exit
    else:
        messagebox.showinfo("Thông báo", main(ip.get(), username.get(), password.get(), name.get()))

root.title("THU THẬP ẢNH")
root.geometry("500x320+{}+{}".format(x, y))

lblTitle = Label(root, text="Phân hệ thu thập ảnh",font=("Times New Roman", 13))
lblTitle.grid(row=0, column=1, ipadx=5, ipady=5)

lblMaLop = Label(root, text="Tên", font=("Times New Roman", 13), width=13)
lblMaLop.grid(row=1, column=0, padx=5, pady=5, ipadx=5, ipady=5)
txtMaLop = Entry(root, width=30, font=("Times New Roman", 13), textvariable=name)
txtMaLop.grid(row=1, column=1, padx=10, pady=10, ipadx=5, ipady=5)

lblIP = Label(root, text="IP", font=("Times New Roman", 13), width=13)
lblIP.grid(row=2, column=0, padx=5, pady=5, ipadx=5, ipady=5)
txtIP = Entry(root, width=30, font=("Times New Roman", 13), textvariable=ip)
txtIP.grid(row=2, column=1, padx=10, pady=10, ipadx=5, ipady=5)

lblUsername = Label(root, text="Username", font=("Times New Roman", 13), width=13)
lblUsername.grid(row=3, column=0, padx=5, pady=5, ipadx=5, ipady=5)
txtUsername = Entry(root, width=30, font=("Times New Roman", 13), textvariable=username)
txtUsername.grid(row=3, column=1, padx=10, pady=10, ipadx=5, ipady=5)

lblPassword = Label(root, text="Password", font=("Times New Roman", 13), width=13)
lblPassword.grid(row=4, column=0, padx=5, pady=5, ipadx=5, ipady=5)
txtPassword = Entry(root, width=30, font=("Times New Roman", 13), textvariable=password)
txtPassword.grid(row=4, column=1, padx=10, pady=10, ipadx=5, ipady=5)

btnTraining = Button(root, text="Bắt đầu", font=("Times New Roman", 13), command=StartCollect)
btnTraining.grid(row=6, column=1, padx=10, pady=10,ipadx=5, ipady=5, sticky="W")

btnThoat = Button(root, text="Thoát", font=("Times New Roman", 13), command=root.destroy)
btnThoat.grid(row=6, column=1, padx=10, pady=10, ipadx=5, ipady=5, sticky="E")

root.mainloop()
