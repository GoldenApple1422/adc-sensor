#!/usr/bin/env python3
# Code Provided By: http://wiki.sunfounder.cc/index.php?title=I%C2%B2C_LCD1602
# You may modify this code if you wish, but do not need to!
import time
import smbus

BUS = smbus.SMBus(1)

class LCD1602():
    def __init__(self, bus_number=1, bg_light=1, address=0x27):
        self.bus = smbus.SMBus(bus_number)
        self.BLEN = bg_light
        self.i2c_address = address

    def write_word(self, data):
        temp = data
        if self.BLEN == 1:
            temp |= 0x08
        else:
            temp &= 0xF7
        self.bus.write_byte(self.i2c_address ,temp)

    def send_command(self, comm):
        # Send bit7-4 firstly
        buf = comm & 0xF0
        buf |= 0x04               # RS = 0, RW = 0, EN = 1
        self.write_word(buf)
        time.sleep(0.002)
        buf &= 0xFB               # Make EN = 0
        self.write_word(buf)

        # Send bit3-0 secondly
        buf = (comm & 0x0F) << 4
        buf |= 0x04               # RS = 0, RW = 0, EN = 1
        self.write_word(buf)
        time.sleep(0.002)
        buf &= 0xFB               # Make EN = 0
        self.write_word(buf)
        time.sleep(0.005)

    def send_data(self, data):
        # Send bit7-4 firstly
        buf = data & 0xF0
        buf |= 0x05               # RS = 1, RW = 0, EN = 1
        self.write_word(buf)
        time.sleep(0.002)
        buf &= 0xFB               # Make EN = 0
        self.write_word(buf)

        # Send bit3-0 secondly
        buf = (data & 0x0F) << 4
        buf |= 0x05               # RS = 1, RW = 0, EN = 1
        self.write_word(buf)
        time.sleep(0.002)
        buf &= 0xFB               # Make EN = 0
        self.write_word(buf)

    def init_display(self):
        try:
            self.send_command(0x33)
            self.send_command(0x32)
            self.send_command(0x28)
            self.send_command(0x0C)
            self.send_command(0x01)
            self.bus.write_byte(self.i2c_address, 0x08)
        except:
            return False
        else:
            return True

    def clear(self):
        self.send_command(0x01) # Clear Screen

    def write(self, x, y, str):
        if x < 0:
            x = 0
        if x > 15:
            x = 15
        if y <0:
            y = 0
        if y > 1:
            y = 1

        # Move cursor
        addr = 0x80 + 0x40 * y + x
        self.send_command(addr)

        for chr in str:
            self.send_data(ord(chr))

if __name__ == '__main__':
    lcd=LCD1602()
    lcd.init_display()
    lcd.write(4, 0, 'Hello')
    lcd.write(7, 1, 'world!')
