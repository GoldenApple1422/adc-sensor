try:
    import smbus
except:
    pass
import math
from time import sleep
from ADS7830 import ADS7830

class Thermometer:
    
    #Overwrite the below constants with their actual values
    #Add your own where useful.
    
    #ADC Constants
    ADC_I2C_ADDRESS=0x48
    ADC_I2C_BUS=1
    THERMISTOR_CHN = 0
    POTENTIOMETER_CHN = 1
    
    #Thermistor Constants
    ZERO_C_IN_KELVIN = 273.15 # Don't change this :-)
    VOLTS = 3.3
    R0 = 10000
    THERMAL_INDEX = 3950
    T0 = 298.15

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
        #R2 = R1 ∗ Vout/(Vin − Vout)
        #T=1/(1/T0 + ln(R/R0 )/B)
        try:
            digital_val = self.adc.read_channel(self.THERMISTOR_CHN)
            digital_volts = digital_val/self.adc.DIGITAL_MAX_VALUE * self.VOLTS
            
            if(digital_volts <= 0 or digital_volts > self.VOLTS):
                raise ValueError("Digital volts not in specified range")
            else:
                r2 = self.R0 * (digital_volts/(self.VOLTS - digital_volts))
                temp_C = 1/((1/self.T0) + math.log(r2/self.R0)/self.THERMAL_INDEX)
                return temp_C - self.ZERO_C_IN_KELVIN
        except Exception as e:
            print(e)
            return 999.0
    
    def get_desired_temp(self):
        '''Reads a digital value from the potentiometer channel of the adc and converts that digital value into a desired temperature in celsius'''
        try:
            digital_val = self.adc.read_channel(self.POTENTIOMETER_CHN)
            desired_temp = digital_val/self.adc.DIGITAL_MAX_VALUE * (self.MAX_TEMP - self.MIN_TEMP) + self.MIN_TEMP
            return desired_temp
        except Exception as e:
            print(e)
            return 999.0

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
    
