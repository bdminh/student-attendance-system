import os
from os.path import dirname
from os.path import join
from os.path import abspath

import sys
sys.path.insert(0, abspath(join(dirname(__file__), "..")))

import tensorflow as tf

import torch
import torch.nn as nn
from torchvision import transforms
from torchvision import datasets

from facenet_pytorch import InceptionResnetV1
from facenet_pytorch import fixed_image_standardization

import numpy as np

from myapp.init import path_root

for gpu in tf.config.experimental.list_physical_devices("GPU"):
    tf.config.experimental.set_memory_growth(gpu, True)
    tf.config.experimental.set_virtual_device_configuration(gpu, [tf.config.experimental.VirtualDeviceConfiguration(memory_limit = 2048)])

device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

try:
    data_path = path_root + '/dataSet/'

    transform = transforms.Compose([transforms.Resize((160, 160)),
                                    #transforms.ColorJitter(),
                                    np.float32,
                                    transforms.ToTensor(),
                                    fixed_image_standardization])

    # khởi tạo dataset
    dataset = datasets.ImageFolder(data_path, transform = transform)

    # trích label từ dataset
    old_dict = dataset.class_to_idx

    label_dict = {}

    #swap key and value
    for key, value in old_dict.items():
        if value in label_dict:
            label_dict[value].append(key)
        else:
            label_dict[value] = key

    if torch.cuda.is_available():
        map_location = lambda storage, loc: storage.cuda()
    else:
        map_location = 'cpu'

    resnet = InceptionResnetV1(pretrained = 'vggface2',
                               classify = True,
                               num_classes = len(label_dict))

    resnet.logits = nn.Sequential(nn.Linear(512, 1024),
                                  nn.ReLU(),
                                  nn.Linear(1024, 1024),
                                  nn.ReLU(),
                                  nn.Linear(1024, len(label_dict)),
                                  nn.Dropout(p = 0.2))

    resnet.load_state_dict(torch.load(path_root + "/trainer/rgb_65.pt", map_location = map_location), strict = False)
    resnet = resnet.eval().to(device)

except Exception as ex:
    print(ex)
    pass
