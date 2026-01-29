import pyautogui as pag
import keyboard

# 配置
USE_POSITION = False  # 是否使用自定义位置参数，选False的话需要自行录制，选True的话需要修改下一个参数
POSITION = [[1150, 547], [1150, 586], [1150, 615]]  # 自定义的位置参数，首次使用可以将上一个的参数改成False录制并记录
RECORD_START = 'l'  # 开始录制热键
RECORD_END = ';'  # 结束录制热键
WAITING = 5  # 两次喂种子之间的间隔时间（秒）


def record_position():
    positions = []
    while True:
        if keyboard.is_pressed(RECORD_START):
            positions.append(tuple(pag.position()))
            pag.sleep(0.01)
        if keyboard.is_pressed(RECORD_END):
            return list(set(positions))


def seed_all(pos, locs):
    pag.moveTo(locs[pos])
    pag.press('a')
    pag.sleep(WAITING)
    return 0 if pos == len(locs) - 1 else pos + 1


if __name__ == '__main__':
    location = 0
    flag = False
    if not USE_POSITION:
        print(f'开始录制，按"{RECORD_START}"键录制鼠标所在位置，按"{RECORD_END}"键结束录制并开始自动喂种子')
        position = record_position()
        print(f'本次录制记录的位置参数为：{position}')
    else:
        print(f'已使用自定义配置开始自动喂种子，自定义位置：{POSITION}')
        position = POSITION
    while True:
        while True:
            location = seed_all(location, position)
            if keyboard.is_pressed('p'):
                flag = True
                break
        if flag:
            break
