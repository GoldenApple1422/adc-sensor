import smbus

class ADS7830:
    
    # Device Constants
    # These are correct, you don't need to change these
    BIT_DEPTH = 8
    DIGITAL_MAX_VALUE = (2 << (BIT_DEPTH - 1)) - 1

    # Register Constants
    # Fill in this section with constants taken from the docs to make your driver more readable
    
    def __init__(self, address, bus=0, differential=False, internal_reference=False):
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
        self.address = address
    
    def read_channel(self, channel):
        '''
        Reads digital value stored in the ADC using i2c
        params:
         - channel: desired analogue channel to read from
        ret: digital value stored in that channel
        '''
        pass

if __name__ =="__main__":
    
    a = ADS7830(0x00)
    print("Address: %d, BitDepth: %d, Max Val: %d"  % (a.address, a.BIT_DEPTH, a.DIGITAL_MAX_VALUE))
