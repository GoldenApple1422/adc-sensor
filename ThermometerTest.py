import Thermometer as T
import pytest
from unittest.mock import Mock


def test_max_desired_temp():
    '''
    An exmaple on how you can mock the ADC to test your code
    Feel free to use this is a starting ground to write tests without requiring hardware.
    To Invoke this test first install pytest:
        > pip install pytest
    Then run from the command line:
        > pytest ThermometerTest.py
    '''
    adc = Mock()
    adc.read_channel.return_value = 255
    adc.DIGITAL_MAX_VALUE = (2 << (8 - 1)) - 1
    thermometer = T.Thermometer(adc)
    measured = thermometer.get_desired_temp()
    expecting = 27.0
    assert measured == expecting, "expecting {expecting} but got {measured} "

def test_min_desired_temp():
    adc = Mock()
    adc.read_channel.return_value = 0
    adc.DIGITAL_MAX_VALUE = (2 << (8 - 1)) - 1
    thermometer = T.Thermometer(adc)
    measured = thermometer.get_desired_temp()
    expecting = 19.0
    assert measured == expecting, "expecting {expecting} but got {measured} "

def test_read_temp():
    adc = Mock()
    adc.read_channel.return_value = 128
    adc.DIGITAL_MAX_VALUE = (2 << (8 - 1)) - 1
    thermometer = T.Thermometer(adc)
    measured = thermometer.get_measured_temp()
    assert measured > 0, "expecting more than 0 got {measured} "
