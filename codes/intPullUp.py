from time import sleep
import RPi.GPIO as GPIO

delay = .1

inPin = 40
outPin = 38

GPIO.setmode(GPIO.BOARD)
GPIO.setup(outPin, GPIO.OUT)
GPIO.setup(inPin, GPIO.IN, pull_up_down)