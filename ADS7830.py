try:
    import smbus
except:
    pass

class ADS7830:
    
    # Device Constants
    # These are correct, you don't need to change these
    BIT_DEPTH = 8
    DIGITAL_MAX_VALUE = (2 << (BIT_DEPTH - 1)) - 1

    # Register Constants
    # Fill in this section with constants taken from the docs to make your driver more readable
    ADC_ON = True
    A0 = 0b000
    A2 = 0b001
    A4 = 0b010
    A6 = 0b011
    A1 = 0b100
    A3 = 0b101
    A5 = 0b110
    A7 = 0b111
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

    PW_DOWN = 0b00
    PW_IOFF_ADON = 0b01
    PW_ION_ADOFF = 0b10
    PW_ION_ADON = 0b11

    
    def __init__(self, address = 0X48, bus=1, differential=False, internal_reference=False):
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
        self.bus = smbus.SMBus(bus)
        self.address = address

    
    def read_channel(self, channel):
        '''
        Reads digital value stored in the ADC using i2c
        params:
         - channel: desired analogue channel to read from
        ret: digital value stored in that channel
        '''
        #SD C2 C1 C0 PD1 PD0 X X

        SD = 0b1 << 7
        if (self.differential):
            SD = 0b0 << 7

        PW = self.PW_DOWN << 2

        if(self.internal_reference and self.ADC_ON):
            PW = self.PW_ION_ADON << 2
        elif(not self.internal_reference and self.ADC_ON):
            PW = self.PW_IOFF_ADON << 2
        elif(self.internal_reference and not self.ADC_ON):
            PW = self.PW_ION_ADOFF << 2

        channelBinary = self.CHANNELS[str(channel)] << 4
        commandByte = SD | channelBinary | PW 
        hexCommandByte = hex(commandByte)
        print(f'Channel {channel}: {commandByte} {bin(commandByte)} {hexCommandByte}')
        value = self.bus.read_byte_data(self.address, commandByte)
        return value

if __name__ =="__main__":
    a = ADS7830()
    a.read_channel(0)
    a.read_channel(1)
    a.read_channel(2)
    print("Address: %d, BitDepth: %d, Max Val: %d"  % (a.address, a.BIT_DEPTH, a.DIGITAL_MAX_VALUE))
