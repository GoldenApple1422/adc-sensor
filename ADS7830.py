# import smbus

class ADS7830:
    
    # Device Constants
    # These are correct, you don't need to change these
    BIT_DEPTH = 8
    DIGITAL_MAX_VALUE = (2 << (BIT_DEPTH - 1)) - 1

    # Register Constants
    # Fill in this section with constants taken from the docs to make your driver more readable
    ADC_ON = True
    A0 = "000"
    A2 = "001"
    A4 = "010"
    A6 = "011"
    A1 = "100"
    A3 = "101"
    A5 = "110"
    A7 = "111"
    CHANNELS = {
        "0": A0,
        "2": A2,
        "4": A4,
        "6": A6,
        "1": A1,
        "3": A3,
        "5": A5,
        "7": A7,
    }

    PW_DOWN = "00"
    PW_IOFF_ADON = "01"
    PW_ION_ADOFF = "10"
    PW_ION_ADON = "11"

    
    def __init__(self, address = 0X00, bus=0, differential=False, internal_reference=False):
        '''
        params:
            - address : i2c address of the device in the circuit
            - bus : i2c bus used
            - differential: whether the adc is set to read in differential or singled-ended mode:
                + False : Single Ended
                + True : Differential
            - internal_reference: whether the adc is set to use an internal_reference:
                + False: No Internal Reference
                + True: Uses Internal Reference
        '''
        self.differential = differential
        self.internal_reference = internal_reference
        # self.bus = smbus.SMBus(bus)
        self.address = address

    
    def read_channel(self, channel):
        '''
        Reads digital value stored in the ADC using i2c
        params:
         - channel: desired analogue channel to read from
        ret: digital value stored in that channel
        '''
        RW = "00"
        SD = "1"
        if (self.differential):
            SD = "0"
        PW = self.PW_DOWN
        if(self.internal_reference and self.ADC_ON):
            PW = self.PW_ION_ADON
        elif(not self.internal_reference and self.ADC_ON):
            PW = self.PW_IOFF_ADON
        elif(self.internal_reference and not self.ADC_ON):
            PW = self.PW_ION_ADOFF

        channelBinary = self.CHANNELS[str(channel)]
        commandByte = SD+channelBinary+PW+RW
        hexByte = hex(int(commandByte, 2))
        print(f'Channel {channel}:  {commandByte} {hexByte}')

if __name__ =="__main__":
    
    a = ADS7830()
    a.read_channel(0)
    a.read_channel(1)
    a.read_channel(2)
    a.read_channel(3)
    a.read_channel(4)
    a.read_channel(5)
    a.read_channel(6)
    a.read_channel(7)

    print("Address: %d, BitDepth: %d, Max Val: %d"  % (a.address, a.BIT_DEPTH, a.DIGITAL_MAX_VALUE))
