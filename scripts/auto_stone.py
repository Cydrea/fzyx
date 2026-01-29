import time
import PIL.ImageGrab

import pyautogui as pag
import keyboard

'''
Chrome，100%缩放，拉到最上，配置仅石头
https://gltyx.github.io/cosmic-collection/
'''

# 配置

# 黑洞位置
BLACK_HOLE = (272, 553)
# 卡牌位置(实测)
# POSITIONS_CARD = [(603, 481), (754, 479), (921, 470), (1065, 478), (1235, 480), (1359, 485),
#                   (1522, 482), (1718, 480), (621, 665), (756, 671), (908, 679),
#                   (1089, 681), (1235, 687), (1381, 695), (1546, 701), (1656, 698)]

# 卡牌位置(原点与xy步长)
START_POINT_X = 600
START_POINT_Y = 480
STEP_X = 160
STEP_Y = 200
# 循环几张卡
COUNT = 24
# 反正就是那个*5的buff
GRAVITY_WAVE = (460, 725)
# 启动
ACTIVATE = 'a'
# 停止
STOP = 'p'
# 等待间隔
INTERVAL = 1


def process_stone(count):
    pag.click(BLACK_HOLE)
    # 点完需要加载一小会
    time.sleep(0.5)
    # 配置式
    # for position in POSITIONS_CARD:
    #     pag.moveTo(position)

    # 循环式，每行8个，超出3行需要换行了
    for y in range(3):
        for x in range(8):
            if count <= 0:
                break
            pag.moveTo((START_POINT_X + x * STEP_X, START_POINT_Y + y * STEP_Y))
            count -= 1
    # 看情况配置
    # time.sleep(0.5)


if __name__ == '__main__':
    times = 0
    time.sleep(3)
    flag = False
    while True:
        while True:
            process_stone(COUNT)
            if times % 40 == 39:
                pag.click(GRAVITY_WAVE)
            times += 1
            if keyboard.is_pressed(STOP):
                flag = True
                break
        if flag:
            break
    print(times)
