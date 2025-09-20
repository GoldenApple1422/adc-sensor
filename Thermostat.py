from Thermometer import Thermometer
from LCD1602 import LCD1602
from gpiozero import Button, LED
from threading import Thread, Event
from time import sleep

class DawsThermoStat:
    # Replace constants below with their actual value
    # Add more constants where required
    # Interace Constants
    BUTTON_GPIO=4
    LED_OFF_GPIO = 17
    LED_ON_GPIO = 27
    LED_COOL_GPIO = 22
    

    def __init__(self):
        '''
        Initializes the Thermostat

        '''
        self.led_on = LED(self.LED_ON_GPIO)
        self.led_off = LED(self.LED_OFF_GPIO)
        self.led_cool = LED(self.LED_COOL_GPIO)
        self.temp = 0
        self.desired_temp = 0
        self.thermometer = Thermometer()
        self.LCD = LCD1602() 
        self.button = Button(self.BUTTON_GPIO)
        self.button_pressed = Event()

    def press_button(self):
        if self.button.is_pressed:
            if(self.button_pressed.is_set):
                self.button_pressed.clear()
                self.led_off.on()
                self.led_on.off()
                self.led_cool.off()
            else:
                self.button_pressed.set()
                self.led_off.off()
                self.led_on.on()
    def read_thermometer_loop(self):
        '''
        Reads from the thermometer
        '''
        while True:
            self.button_pressed.wait()
            self.temp = self.thermometer.get_measured_temp
            self.desired_temp = self.thermometer.get_desired_temp
            if self.temp > self.desired_temp:
                self.led_cool.on()
            elif self.temp <= self.desired_temp:
                self.led_cool.off() 
            sleep(0.3)
            
    
    def write_lcd_loop(self):
        '''
        Writes to The Screen
        '''
        while True:
            self.button_pressed.wait()
            sleep(0.3)


    def run(self):
        '''
        Sets up threads
        '''
        # This is an example of setting up a thread to run the thread_thermometer loop
       
        thermometer_thread = Thread(target = self.read_thermometer_loop)
        lcd_thread = Thread(target = self.write_lcd_loop)
        button_thread = Thread(target = self.press_button)
        
        
        thermometer_thread.start()
        lcd_thread.start()
        button_thread.start()
        #.join Waits for the thermometer thread to stop running
        
        thermometer_thread.join()
        lcd_thread.join()
        button_thread.join()



if __name__ == "__main__":
    try:
        thermostat = DawsThermoStat()
        thermostat.run()
    except KeyboardInterrupt:
        print('Exiting')

