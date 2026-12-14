"""LEDの明るさをPWMで徐々に上げ下げする"""

import time
import RPi.GPIO as GPIO

LED_PIN = 17


def setup():
    global pwm_led
    print("-----setup-----")
    GPIO.setmode(GPIO.BCM)
    GPIO.setup(LED_PIN, GPIO.OUT, initial=GPIO.LOW)
    pwm_led = GPIO.PWM(LED_PIN, 1000)
    pwm_led.start(0)


def loop():
    print("-----loop-----")
    while True:
        for dc in range(0, 101):
            pwm_led.ChangeDutyCycle(dc)
            time.sleep(0.01)
        time.sleep(1)

        for dc in range(100, -1, -1):
            pwm_led.ChangeDutyCycle(dc)
            time.sleep(0.01)
        time.sleep(1)


def destroy():
    print("-----destroy-----")
    pwm_led.stop()
    GPIO.cleanup()


if __name__ == "__main__":
    try:
        setup()
        loop()
    except KeyboardInterrupt:
        pass
    finally:
        destroy()
