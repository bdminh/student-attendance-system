import cv2
import os

import torch
import torch.nn as nn
import PIL.Image as Image

from matplotlib import pyplot
from numpy import asarray
from scipy.spatial.distance import cosine

from keras_vggface.vggface import VGGFace
from keras_vggface.utils import preprocess_input

from myapp.Model.HSSVGV import HSSV
from myapp.Model.DSDiemDanh import DSDD
from myapp.Core.arguments import args

from myapp.setup.st_model import device, transform, label_dict
from myapp.setup.st_model import resnet

from myapp.setup.utils import IMG_WIDTH, IMG_HEIGHT
from myapp.setup.utils import get_outputs_names, post_process
from myapp.setup.utils import CONF_THRESHOLD, NMS_THRESHOLD, COLOR_RED
from myapp.init import path_root

# Give the configuration and weight files for the model and load the network
# using them.
net = cv2.dnn.readNetFromDarknet(args.model_cfg, args.model_weights)
net.setPreferableBackend(cv2.dnn.DNN_BACKEND_OPENCV)
net.setPreferableTarget(cv2.dnn.DNN_TARGET_CPU)


class yolo():
    instance = None

    def __init__(self):
        self.offset = 10

        # Show image
        self.font = cv2.FONT_HERSHEY_SIMPLEX
        self.fontScale = 0.75  # 1.5
        self.color = (0, 255, 0)
        self.thickness = 2
        self.model = VGGFace(model = 'resnet50', include_top = False, input_shape = (224, 224, 3), pooling = 'avg')

    #Singleton
    def Instance():
        if yolo.instance is None:
            yolo.instance = yolo()

        return yolo.instance

    def ConvertTime(self, Time):
        hours, minutes, seconds = (str(i) for i in Time.split(':'))
        return f"{hours}-{minutes}"

    # extract a single face from a given photograph
    def extract_face(self, filename, required_size = (224, 224)):
        # load image from file
        pixels = pyplot.imread(filename)

        face = pixels
        
        image = Image.fromarray(face)
        image = image.resize(required_size)
        
        face_array = asarray(image)
        return face_array

    # extract faces and calculate face embeddings for a list of photo files
    def get_embeddings(self, filenames):
        # extract faces
        faces = [self.extract_face(f) for f in filenames]

        # convert into an array of samples
        samples = asarray(faces, 'float32')

        # prepare the face for the model, e.g. center pixels
        samples = preprocess_input(samples, version = 2)

        # perform prediction
        yhat = self.model.predict(samples)
        return yhat

    # determine if a candidate face is a match for a known face
    def is_match(self, known_embedding, candidate_embedding, thresh = 0.5):
        # calculate distance between embeddings
        score = cosine(known_embedding, candidate_embedding)

        if score <= thresh:
            return True
        else:
            return False

    def getFaces(self, frame):
        # Create a 4D blob from a frame.
        blob = cv2.dnn.blobFromImage(frame, 1 / 255, (IMG_WIDTH, IMG_HEIGHT), [0, 0, 0], 1, crop = False)

        # Sets the input to the network
        net.setInput(blob)

        # Runs the forward pass to get output of the output layers
        outs = net.forward(get_outputs_names(net))
        
        # Remove the bounding boxes with low confidence
        faces = post_process(frame, outs, CONF_THRESHOLD, NMS_THRESHOLD)
        
        return faces

    def CompareFace(self, imagepath, name):
        filenames = []

        listofname = os.listdir(f"dataSet/{name}")[0]

        filenames.append(f"dataSet/{name}/{listofname}")
        filenames.append(imagepath)

        self.pathDataSet = path_root + f"/dataSet/{name}/{listofname}"

        # get embeddings file filenames
        embeddings = self.get_embeddings(filenames)

        # define sharon stone
        person_detected_id = embeddings[1]

        return self.is_match(embeddings[0], person_detected_id)

    def GetNumberFaces(self, faces):
        # initialize the set of information we'll displaying on the frame
        info = [('number of faces detected', '{}'.format(len(faces)))]
        return info

    def CreateFolder(self, path):
        if not os.path.exists(path):
            os.mkdir(path)
    
    def SaveImage(self, path, image):
        if os.path.exists(path):
            os.remove(path)
    
        cv2.imwrite(path, image)

    def GetBoundingBox(self, frame, idcamera):
        faces = self.getFaces(frame)
        info = self.GetNumberFaces(faces)

        for (i, (txt, val)) in enumerate(info):
            text = '{}: {}'.format(txt, val)
            cv2.putText(frame, text, (10, (i * 20) + 20), self.font, 0.7, COLOR_RED, 2)
    
        for (x, y, w, h) in faces:
            face = frame[y - self.offset: y + h + self.offset, x - self.offset: x + w + self.offset, :]
                
            if face is not None:
                face = cv2.resize(face, dsize = (160, 160), interpolation = cv2.INTER_AREA)
                
                imagename = path_root + "/images/{}.jpg".format(idcamera)
                self.SaveImage(imagename, face)
                img = Image.open(imagename)
                        
                face = transform(img)
                        
                with torch.no_grad():
                    face_tensor_expand = face.unsqueeze(0).to(device)
                    prediction = resnet(face_tensor_expand)
    
                    softmax = nn.Softmax(dim = 1)
                    result = softmax(prediction)
    
                    name, prob = label_dict[torch.argmax(result).item()], result.max()
            
                    if prob > 0.8 and self.CompareFace(imagename, name):
                        # Draw rectangle on frame
                        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 0, 255), thickness = self.thickness)

                        cv2.putText(frame, name + "-" + str(round(float(prob), 2)), (x, y), self.font, self.fontScale, self.color, self.thickness)

        return frame

    def DiemDanh(self, frame, idcamera, idtimework, idgv, date, time, malop):
        faces = self.getFaces(frame)
        info = self.GetNumberFaces(faces)

        for (i, (txt, val)) in enumerate(info):
            text = '{}: {}'.format(txt, val)
            cv2.putText(frame, text, (10, (i * 20) + 20), self.font, 0.7, COLOR_RED, 2)
    
        for (x, y, w, h) in faces:
            face = frame[y - self.offset: y + h + self.offset, x - self.offset: x + w + self.offset, :]
                
            if face is not None:
                face = cv2.resize(face, dsize = (160, 160), interpolation = cv2.INTER_AREA)

                imagename = path_root + "/images/{}.jpg".format(idtimework) #image tạm để detect
                self.SaveImage(imagename, face)
                img = Image.open(imagename)
                face1 = transform(img)
                        
                with torch.no_grad():
                    face_tensor_expand = face1.unsqueeze(0).to(device)
                    prediction = resnet(face_tensor_expand)
    
                    softmax = nn.Softmax(dim = 1)
                    result = softmax(prediction)

                    #name là username của hs
                    name, prob = label_dict[torch.argmax(result).item()], result.max()
            
                    if prob > 0.8 and self.CompareFace(imagename, name):
                        idhssv = HSSV.Instance().HSSV_GetID(name)

                        if HSSV.Instance().GV_CheckUsername(name, idtimework) and (not DSDD.Instance().CheckMaHocSinh_DD(idtimework, idhssv)):
                            t = self.ConvertTime(time)

                            folder = path_root + f"/DiemDanh/{date}-{t}-{malop}"
                            self.CreateFolder(folder)

                            imagepath = folder + f"/{name}.jpg"
                            self.SaveImage(imagepath, face)

                            image3x4Name = os.listdir(path_root + f"/dataSet/{name}")[0]
                            image3x4Path = path_root + f"/dataSet/{name}/{image3x4Name}"

                            msg = DSDD.Instance().InsertHocSinh_DD(idhssv, idtimework, idgv, 'c', imagepath, image3x4Path)

                        # Draw rectangle on frame
                        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 0, 255), thickness = self.thickness)

                        cv2.putText(frame, name + "-" + str(round(float(prob), 2)), (x, y), self.font, self.fontScale, self.color, self.thickness)

        return frame



        