"""ボタンを押すと赤色LEDの明るさを切り替え、緑色LEDを点灯する"""

import time
import RPi.GPIO as GPIO

RED_LED_PIN = 17
GREEN_LED_PIN = 27
BTN_PIN = 26


def setup():
    print("-----setup-----")
    global red_pwm
    GPIO.setmode(GPIO.BCM)
    GPIO.setup(BTN_PIN, GPIO.IN, pull_up_down=GPIO.PUD_UP)
    GPIO.setup([RED_LED_PIN, GREEN_LED_PIN], GPIO.OUT, initial=GPIO.LOW)
    GPIO.add_event_detect(BTN_PIN, GPIO.FALLING, callback=btn_callback, bouncetime=200)
    red_pwm = GPIO.PWM(RED_LED_PIN, 1000)
    red_pwm.start(100)


def btn_callback(channel):
    """ボタンが押されたときに呼ばれる関数"""
    print("POWER ON!!")
    red_pwm.stop()
    GPIO.output(GREEN_LED_PIN, GPIO.HIGH)
    time.sleep(5)

    print("POWER OFF!!")
    GPIO.output(GREEN_LED_PIN, GPIO.LOW)
    red_pwm.start(0)


def loop():
    print("-----loop-----")
    while True:
        for d in range(1, 101):
            red_pwm.ChangeDutyCycle(d)
            time.sleep(0.01)
        time.sleep(1)

        for d in range(100, -1, -1):
            red_pwm.ChangeDutyCycle(d)
            time.sleep(0.01)
        time.sleep(1)


def destroy():
    print("-----destroy-----")
    GPIO.output((RED_LED_PIN, GREEN_LED_PIN), GPIO.LOW)
    GPIO.cleanup()


if __name__ == "__main__":
    try:
        setup()
        loop()
    except KeyboardInterrupt:
        pass
    finally:
        destroy()
