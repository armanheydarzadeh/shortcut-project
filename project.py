from pynput import keyboard
import os 

def on_active():
    print("shortcut detected !")

def open_file():
    os.startfile("test.txt")

def show_folder():
    files = os.listdir("D:\Almas rayaneh\PycharmProjects\PythonProject\git")
    for file in files :
        print(file)




with keyboard.GlobalHotKeys({'<ctrl>+<alt>+d' : on_active ,
                             '<ctrl>+<alt>+o' : open_file ,
                             '<ctrl>+<alt>+l' : show_folder
                             }) as listener:
    listener.join()

















