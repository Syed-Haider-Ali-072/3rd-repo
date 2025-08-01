from kivymd.app import MDApp
from kivymd.uix.label import MDLabel

class Main_app(MDApp):
    def build(self):
        return MDLabel(text="Welcome to Haider World ",halign="center")
if __name__ == '__main__':
    Main_APP().run()
