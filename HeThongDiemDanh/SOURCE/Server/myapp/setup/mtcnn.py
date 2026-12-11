import os
from os.path import dirname
from os.path import join
from os.path import abspath

import sys
sys.path.insert(0, abspath(join(dirname(__file__), "..")))

import cv2 
from datetime import datetime
from facenet_pytorch import MTCNN

from myapp.init import path_root
from myapp.setup.st_model import device
from myapp.setup.st_model import resnet
from myapp.Model.ImagesUpload import ImagesUpload

class FaceDetector(object):
    """
    Face detector class
    """

    instance = None

    #Singleton
    def Instance():
        if FaceDetector.instance is None:
            FaceDetector.instance = FaceDetector()

        return FaceDetector.instance

    def __init__(self):
        self.mtcnn = MTCNN(image_size = 160,
                           min_face_size = 80,
                           factor = 0.6,
                           keep_all = False,
                           margin = 20,
                           device = device,
                           thresholds = [0.6, 0.7, 0.87],
                           post_process = False)

        self.my_model = resnet
        self.offset = 10

    def _draw(self, frame, boxes, probs, landmarks, username, idhssv):
        """
        Draw landmarks and boxes for each face detected
        """
        try:
            for box, prob, ld in zip(boxes, probs, landmarks):
                date = datetime.today().strftime('%Y-%m-%d')
                image = frame.copy()
                image = image[int(box[1]) - self.offset: int(box[3]) + self.offset, int(box[0]) - self.offset: int(box[2]) + self.offset]

                # 0 1 2 3 y x h w
                face = cv2.resize(image, dsize = (160, 160), interpolation = cv2.INTER_AREA)
                
                i = 0
                
                while True:
                    filename = path_root + "/HSSV_UploadImage/{}/{}-{}.jpg".format(username, username, i)
                
                    if not os.path.exists(filename):
                        cv2.imwrite(filename, face)
                        ImagesUpload.Instance().HSSV_InsertImage(idhssv, filename, date)
                        break

                    i = i + 1

        except:
            pass

        return frame

    def run(self, frame, username, idhssv):
        """
            Run the FaceDetector and draw landmarks and boxes around detected faces
        """
        
        try:
            # detect face box, probability and landmarks
            boxes, probs, landmarks = self.mtcnn.detect(frame, landmarks = True)

            # draw on frame
            self._draw(frame, boxes, probs, landmarks, username, idhssv)
            
        except:
            pass


