import PIL.ImageGrab
import keyboard
import pyautogui as pag

# 配置项
RECORD = 'a'
END = 'p'


def record_position():
    return pag.position()


def get_colour(position):
    screenshot = PIL.ImageGrab.grab()
    colour = screenshot.getpixel(position)
    return colour


if __name__ == '__main__':
    while True:
        if keyboard.is_pressed(RECORD):
            pos = tuple(record_position())
            c = get_colour(pos)
            print(f'current position is {pos}, colour is {c}')
        if keyboard.is_pressed(END):
            break
