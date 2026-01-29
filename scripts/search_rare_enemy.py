# -*- coding: utf-8 -*-
import datetime
import PIL.ImageGrab
import keyboard
import pyautogui as pag
"""
在此处配置脚本参数
"""
CONFIG = {
    'combat_time': 10,  # 遇到稀有怪后的战斗时间（秒）
    'map_key': '2',     # 地图快捷键
    'start_key': 'l',   # 开始热键
    'end_key': 'p',     # 中止热键
    'notice': 100,      # 重试多少次后通知一次
}


def get_colour(position):
    screenshot = PIL.ImageGrab.grab()
    colour = screenshot.getpixel(position)
    return colour


def find_enemy(combat_time, start_at, retries, enemy_count=0):
    print(
        f'found! enemy no.{enemy_count + 1}, tried {retries + 1} times, using time {(datetime.datetime.now() - start_at).seconds / 60:.2f} min')
    pag.sleep(combat_time)
    enemy_count += 1
    return datetime.datetime.now()


def search(position, cfg):
    '''
    这是主方法！！！
    :param cfg: 配置表，在最上面修改
    :param position: 鼠标位置，初始化的时候会传一次
    :return:
    '''
    print('start searching')
    # 初始化
    count = retries = total_retries = 0
    t0 = cur_time = datetime.datetime.now()

    # 配置
    combat_time = cfg['combat_time']
    map_key = cfg['map_key']
    end_key = cfg['end_key']
    notice = cfg['notice']
    while True:
        pag.press(map_key)
        pixel = get_colour(position)
        if keyboard.is_pressed(end_key):
            time_diff = (datetime.datetime.now() - t0).seconds / 60
            print(
                f'finish searching, tried {total_retries} times, using time {time_diff:.2f} min, found {count} target enemies (enemy).')
            print(
                f'average times tried per enemy: {total_retries / count:.2f}, average time used per enemy: {time_diff / count:.2f}')
            break
        if not pixel == (255, 255, 255):
            # pag.sleep(0.02)
            pag.press('d')
            retries += 1
            total_retries += 1
            # retries != 0 and retires % notice == 0
            if retries and not retries % notice:
                print(f'tried {retries} times')
        else:
            cur_time = find_enemy(combat_time=combat_time, start_at=cur_time, retries=retries, enemy_count=count)
            count += 1
            retries = 0
            total_retries += 1
    return True


if __name__ == "__main__":
    flag = False
    while True:
        if keyboard.is_pressed(CONFIG['start_key']):
            flag = search(pag.position(), CONFIG)
        if flag:
            break
