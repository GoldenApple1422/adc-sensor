from Thermometer import Thermometer
from LCD1602 import LCD1602
from gpiozero import Button, LED
from threading import Thread
from time import sleep

class DawsThermoStat:
    # Replace constants below with their actual value
    # Add more constants where required
    # Interace Constants
    BUTTON_GPIO=0
    

    def __init__(self):
        '''
        Initializes the Thermostat

        '''
        self.thermometer = Thermometer()
        self.LCD = LCD1602() 
        self.button = Button(self.BUTTON_GPIO)

    def read_thermometer_loop(self):
        '''
        Reads from the thermometer
        '''
        pass
    
    def write_lcd_loop(self):
        '''
        Writes to The Screen
        '''
        pass


    def run(self):
        '''
        Sets up threads
        '''
        # This is an example of setting up a thread to run the thread_thermometer loop
        thermometer_thread = Thread(target = self.read_thermometer_loop)
        thermometer_thread.start()
        #.join Waits for the thermometer thread to stop running
        thermometer_thread.join()



if __name__ == "__main__":
    try:
        thermostat = DawsThermoStat()
        thermostat.run()
    except KeyboardInterrupt:
        print('Exiting')

