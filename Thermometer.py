import smbus
import math
from time import sleep

class ADS7830:
    
    # ADS7830 REGISTER CONSTANTS
    SINGLE_ENDED_INPUTS = 0x80
    DIFFERENTIAL_INPUTS = 0x00

    CHANNEL_MASK = 0x70
    CHANNEL_0 = 0x00
    CHANNEL_2 = 0x10
    CHANNEL_4 = 0x20
    CHANNEL_6 = 0x30
    CHANNEL_1 = 0x40
    CHANNEL_3 = 0x50
    CHANNEL_5 = 0x60
    CHANNEL_7 = 0x70

    AD_CONVERTER_ON = 0x04
    AD_CONVERTER_OFF = 0x00
    
    INTERNAL_REFERENCE_ON = 0x08
    INTERNAL_REFERENCE_OFF = 0x00

    def __init__(self, address, bus=0, differential=False, internal_reference=False):
        if differential:
            self.sd = self.DIFFERENTIAL_INPUTS
        else:
            self.sd = self.SINGLE_ENDED_INPUTS

        if internal_reference:
            self.iref = self.INTERNAL_REFERENCE_ON
        else:
            self.iref = self.INTERNAL_REFERENCE_OFF
        self.channel_map= {0: self.CHANNEL_0, 1: self.CHANNEL_1, 2: self.CHANNEL_2, 3: self.CHANNEL_3, 4: self.CHANNEL_4, 5: self.CHANNEL_5, 6: self.CHANNEL_6, 7: self.CHANNEL_7}
        self.bus = smbus.SMBus(bus)
        self.address = address

    def read_channel(self, channel):
        register = self.sd | self.channel_map[channel] | self.iref | self.AD_CONVERTER_ON

        return self.bus.read_byte_data(self.address, register)

class Thermometer:
    
    #ADC Constants

    ADC_I2C_ADDRESS=0x48
    ADC_I2C_BUS=0

    THERMISTOR_CHANNEL=0
    POTENTIOMETER_CHANNEL=1
    
    #Thermistor Constants
    ADC_MAX_VALUE = (2<<8 - 1)
    V_REF = 3.3
    R_REF = 10000
    
    B= 3950.0
    T_REF = 298.15
    ZERO_C_IN_KELVIN = 273.15

    #Potentiometer Constants
    MIN_TEMP=17
    MAX_TEMP=32

    def __init__(self, adc = None):
        '''
        default adc can be overridden to provide a mock of the underlying hardware
        '''
        if (adc is None):
            self.adc = ADS7830(self.ADC_I2C_ADDRESS, self.ADC_I2C_BUS)
        else:
            self.adc = adc

    def get_measured_temp(self):
        value = self.adc.read_channel(self.THERMISTOR_CHANNEL)
        voltage = value / self.ADC_MAX_VALUE * self.V_REF
        resistance = self.R_REF * voltage /( self.V_REF - voltage)
        temp_K = 1/(1/(self.T_REF) + math.log(resistance/self.R_REF)/self.B)
        temp_C = temp_K - self.ZERO_C_IN_KELVIN
        return temp_C
    
    def get_desired_temp(self):
        value = self.adc.read_channel(self.POTENTIOMETER_CHANNEL)
        desired_temp = (value / self.ADC_MAX_VALUE) * (self.MAX_TEMP - self.MIN_TEMP) + self.MIN_TEMP
        return desired_temp

if __name__ == "__main__":
    t = Thermometer()
    try:
        while True:
            measured = t.get_measured_temp()
            desired = t.get_desired_temp()
            print("Measured %.2f %.2f"%(measured, desired))
            sleep(0.1)
    except KeyboardInterrupt:
        print("Bai!")
    
