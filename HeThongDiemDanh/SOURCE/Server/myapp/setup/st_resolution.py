# importing enum for enumerations
import enum

# creating enumerations using class
class Resolution(enum.Enum):
    p480 = (720, 480)
    p576 = (720, 576)
    p720 = (1280, 720)
    p1080 = (1920, 1080)
    k4 = (3840, 2160)
    k8 = (7680, 4320)
