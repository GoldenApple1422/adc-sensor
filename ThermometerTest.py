import Thermometer as T
import pytest
from unittest.mock import Mock


def test_read_temp():
    '''
    An exmaple on how you can mock the ADC to test your code
    Feel free to use this is a starting ground to write tests without requiring hardware.
    To Invoke this test first install pytest:
        > pip install pytest
    Then run from the command line:
        > pytest ThermometerTest.py
    '''
    adc = Mock()
    adc.read_channel.return_value = 189
    adc.DIGITAL_MAX_VALUE = (2 << (8 - 1)) - 1
    thermometer = T.Thermometer(adc)
    measured = thermometer.get_measured_temp()
    assert measured < 0
