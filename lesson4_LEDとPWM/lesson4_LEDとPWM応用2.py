"""ボタンを押すと車用と歩行者用の信号を切り替える信号機"""

import time
import RPi.GPIO as GPIO
from typing import Literal

car_pins = {"red": 17, "yellow": 27, "green": 22}
walk_pins = {"red": 6, "green": 13}
btn_pin = 26

car2walk_interval = 3
car2walk_blank = 1
walk_interval = 5
walk2car_interval = 3
walk2car_blank = 1


def setup():
    print("-----setup-----")
    GPIO.setmode(GPIO.BCM)
    GPIO.setup([*car_pins.values(), *walk_pins.values()], GPIO.OUT, initial=GPIO.LOW)
    GPIO.setup(btn_pin, GPIO.IN, pull_up_down=GPIO.PUD_UP)


def change_stoplight(
    kind: Literal["car", "walk"], color: Literal["red", "yellow", "green"]
):
    if kind == "car":
        enable_pin = car_pins[color]
        disable_pins = [i for i in car_pins.values() if i != enable_pin]
    elif kind == "walk":
        enable_pin = walk_pins[color]
        disable_pins = [i for i in walk_pins.values() if i != enable_pin]

    GPIO.output(enable_pin, GPIO.HIGH)
    GPIO.output(disable_pins, GPIO.LOW)


def loop():
    print("-----loop-----")

    # 初期値(車:緑, 歩:赤)
    change_stoplight("car", "green")
    change_stoplight("walk", "red")

    while True:
        if GPIO.input(btn_pin) == GPIO.LOW:
            # 車: 緑->黄
            change_stoplight("car", "yellow")
            time.sleep(car2walk_interval)

            # 車: 黄->赤
            change_stoplight("car", "red")

            # 赤, 赤の安全確保時間
            time.sleep(car2walk_blank)

            # 歩: 赤->緑
            change_stoplight("walk", "green")
            time.sleep(walk_interval)

            # 歩: 緑->緑点滅
            for _ in range(walk2car_interval):
                GPIO.output(walk_pins["green"], GPIO.LOW)
                time.sleep(0.5)
                GPIO.output(walk_pins["green"], GPIO.HIGH)
                time.sleep(0.5)

            # 歩: 緑点滅->赤
            change_stoplight("walk", "red")

            # 赤, 赤の安全確保時間
            time.sleep(walk2car_blank)

            # 車 赤->緑
            change_stoplight("car", "green")


def destroy():
    print("-----destroy-----")
    GPIO.cleanup()


if __name__ == "__main__":
    try:
        setup()
        loop()
    except KeyboardInterrupt:
        pass
    finally:
        destroy()
