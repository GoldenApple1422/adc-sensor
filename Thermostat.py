from Thermometer import Thermometer
from LCD1602 import LCD1602
from gpiozero import Button, LED
from threading import Thread
from time import sleep
class DawsThermoStat:
    # Interace Constants
    RED_LED_GPIO=17
    BLUE_LED_GPIO=27
    GREEN_LED_GPIO=18
    BUTTON_GPIO=21
    #

    def __init__(self):
        self.thermometer = Thermometer()
        self.LCD = LCD1602() 
        self.button = Button(self.BUTTON_GPIO)
        self.button.when_pressed = self.toggle_state
        self.green_led = LED(self.GREEN_LED_GPIO)

    def read_thermometer_loop(self):
        '''
        Reads from the thermometer
        '''
        while(True):
            value = self.thermometer.get_measured_temp()
            print(value)
            sleep(1)
        pass
    
    def write_lcd_loop(self):
        '''
        Writes to The Screen
        '''
        pass

    def toggle_state(self):
        print("Toggle!")
        self.green_led.toggle()

    def run(self):
        '''
        Sets up threads
        '''
        thermometer_thread = Thread(target = self.read_thermometer_loop)
        thermometer_thread.run()
        thermometer_thread.join()        



if __name__ == "__main__":
    try:
        thermostat = DawsThermoStat()
        thermostat.run()
    except KeyboardInterrupt:
        print('Exiting')

