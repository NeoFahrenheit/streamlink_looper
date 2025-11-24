from wx import App

from core.frames.main_wxframe import MainFrame

if __name__ == "__main__":
    app = App()
    frame = MainFrame(None)
    frame.Show()
    app.MainLoop()
