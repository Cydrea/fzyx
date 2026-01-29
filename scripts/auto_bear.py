import time
import PIL.ImageGrab

import pyautogui as pag
import keyboard

'''
Chrome，100%缩放，拉到最下
https://g1tyx.github.io/the-climb/index2.html
'''

# 配置

# 三连点位置
POSITION = (978, 655)
# 判断战斗进行条件（按照指定位置颜色）
POSITION_BEAR = (955, 429)
# 启动
ACTIVATE = 'a'
# 停止
STOP = 'p'
# 等待间隔
INTERVAL = 1
# 自动化
AUTO = True


def process_bear(times):
    for _ in range(times):
        pag.click(POSITION)


def get_colour(position):
    screenshot = PIL.ImageGrab.grab()
    colour = screenshot.getpixel(position)
    return colour


if __name__ == '__main__':
    location = 0
    flag = False
    if AUTO:
        time.sleep(5)
    while True:
        while True:
            if keyboard.is_pressed(STOP):
                flag = True
                break
            if AUTO:
                pixel = get_colour(POSITION_BEAR)
                if pixel == (255, 255, 255):
                    pag.click(POSITION)
            else:
                if keyboard.is_pressed(ACTIVATE):
                    # 3次先写成魔法数字
                    process_bear(3)
        if flag:
            break
