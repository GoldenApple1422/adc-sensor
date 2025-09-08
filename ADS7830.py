import smbus

class ADS7830:
    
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
        command = self.sd | self.channel_map[channel] | self.iref | self.AD_CONVERTER_ON

        return self.bus.read_byte_data(self.address, command)
