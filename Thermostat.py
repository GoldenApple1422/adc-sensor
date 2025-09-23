from Thermometer import Thermometer
from LCD1602 import LCD1602
from gpiozero import Button, LED
from threading import Thread, Event
from time import sleep
from datetime import datetime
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
        self.LCD.init_display()
        self.button = Button(self.BUTTON_GPIO)
        self.button_on = Event()

    def set_led_off(self):
        #Red on, green off, blue off, clears lcd screen and clears button
        self.led_off.on()
        self.led_on.off()
        self.led_cool.off()
        self.button_on.clear()
        self.LCD.clear()
            
    def set_led_on(self):
        #Red off, green on, blue not affected, sets button
        self.led_off.off()
        self.led_on.on()
        self.button_on.set()

    def press_button(self):
        while True:
            if self.button.is_pressed:
                if self.button_on.is_set():
                    self.set_led_off()
                else:
                    self.set_led_on()
            sleep(0.2)

    def read_thermometer_loop(self):
        '''
        Reads from the thermometer
        '''
        while True:
            self.button_on.wait()
            if self.button_on.is_set():
                self.temp = self.thermometer.get_measured_temp()
                self.desired_temp = self.thermometer.get_desired_temp()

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
            self.button_on.wait()
            if self.button_on.is_set():
                self.LCD.clear()

                temp_string = 'T:'+str(round(self.temp, 2))
                desired_string = 'Desired:'+str(round(self.desired_temp, 2))
                time = datetime.now().strftime('%H:%M')
                self.LCD.write(0, 0, temp_string)
                self.LCD.write(8, 0, time)
                self.LCD.write(0, 1, desired_string)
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

