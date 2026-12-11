import argparse
import os

parser = argparse.ArgumentParser()
parser.add_argument('--model-cfg', type = str, default = './cfg/yolov3-face.cfg', help = 'path to config file')
parser.add_argument('--model-weights', type = str, default = './model-weights/yolov3-wider_16000.weights', help = 'path to weights of model')
parser.add_argument('--image', type = str, default = '', help = 'path to image file')
parser.add_argument('--video', type = str, default = r"D:\vggface2\Video_test\Adam Sandler.mp4", help = 'path to video file')
parser.add_argument('--src', type = int, default = 0, help = 'source of the camera')
parser.add_argument('--output-dir', type = str, default = 'outputs/', help = 'path to the output directory')

parser.add_argument("-H", "--host", type = str, default = '0.0.0.0', help = "Address to broadcast")
parser.add_argument('-p', '--port', type = int, default = 5000, help = "Running port")
parser.add_argument("-f", "--frame-count", type = int, default = 32, help = "# of frames used to construct the background model")

args = parser.parse_args()

# check outputs directory
if not os.path.exists(args.output_dir):
    print('==> Creating the {} directory...'.format(args.output_dir))
    os.makedirs(args.output_dir)
else:
    print('==> Skipping create the {} directory...'.format(args.output_dir))

