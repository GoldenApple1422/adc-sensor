import smbus
import math
from time import sleep
from ADS7830 import ADS7830

class Thermometer:
    
    #Overwrite the below constants with their actual values
    #Add your own where useful.
    
    #ADC Constants
    ADC_I2C_ADDRESS=0x48
    ADC_I2C_BUS=1
    
    
    #Thermistor Constants
    ZERO_C_IN_KELVIN = 273.15 # Don't change this :-)
    VOLTS = 3.3
    

    #Potentiometer Constants
    MIN_TEMP=19
    MAX_TEMP=27

    def __init__(self, adc = None):
        '''
        Intizializes the thermometer
        Default adc can be overridden to provide a mock of the underlying hardware
        '''
        if (adc is None):
            self.adc = ADS7830(self.ADC_I2C_ADDRESS, self.ADC_I2C_BUS)
        else:
            self.adc = adc

    def get_measured_temp(self):
        '''
        Reads a digital value from the thermistor channel of the adc and converts that digital value  into temperature in celsius
        '''
        temp_C = 0
        return temp_C
    
    def get_desired_temp(self):
        '''Reads a digital value from the potentiometer channel of the adc and converts that digital value into a desired temperature in celsius'''
        desired_temp = 0
        return desired_temp

if __name__ == "__main__":
    t = Thermometer()
    try:
        print("Thermometer Example Implementation")
        while True:
            measured = t.get_measured_temp()
            desired = t.get_desired_temp()
            print("Measured %.2f %.2f"%(measured, desired))
            sleep(0.1)
    except KeyboardInterrupt:
        print("Exiting!")
    
