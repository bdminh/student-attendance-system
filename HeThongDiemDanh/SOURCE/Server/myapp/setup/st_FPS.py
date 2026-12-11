from imutils.video import FPS

class CFPS():
    instance = None

    #Singleton
    def Instance():
        if CFPS.instance is None:
            CFPS.instance = CFPS()

        return CFPS.instance

    def start(self):
        return FPS().start()

    def update(self):
        return FPS().update()

    def stop(self):
        return FPS().stop()


