# 420-540-DW1: DawsThermoStat

## Design Decisions
I used a dictionary for the channel values as it is easier to understand personnaly.

## Prep Questions

### ADC Questions

**Prep Question 1** Using the address byte description as a guide. How many ADS7830 devices could be connected to the same circuit?

On the address byte, the first 5 are preset and the last one specifies if it is a read or write operation.
Therefore only the bits at d1 and d0 can change.
Since each can be 0 or 1, the byte combination for d1 and d0 are either for (d1, d0) (0,1) (1,0) (0,0) and (1,1)
each different combination, there can be upto **4 unique addresses, hence upto 4 different devices** can connect to the circuit 

**Prep Question 2** Based on the documentation and the circuit diagram provided, what I2C address should you use to connect to the ADS7830 used in the circuit.

Since both D1 and D0 are connected to the GND, both would be set to 0. Hence the address would be **1001000+R/W or 0x48**

**Prep Question 3** Based on the documentation and the circuit diagram provided, what command byte will you use to read the thermistor's value? what comand byte will you use to read the potentiometer's value? The device is operating in Single Ended Mode, with Internal Reference OFF and the Analogue Digital Converter ON.

Command Byte
MSB 6 5 4 3 2 1 LSB
SD C2 C1 C0 PD1 PD0 X X
Since we are on single ended mode with internal ref off and adc on, SD byte is 1 and pd1 pd0 are 0 1 respectively
X X are basically just 0
For A0, C2 C1 C0 are 0 0 0 respectively and for A1 it is 1 0 0
Therefore, **for the thermistor (on A0) the byte is 1 000 01 00**
For the **potentiometer (A1) the byte 1 100 01 00**

### Thermistor Questions
**Prep Question 4** Using the Circuit Diagram as a reference: Which of the values Vin, R1, R2 and Vout are constant in the resisistive divider? For the constants, what are their values. For those that aren't constant, which are measurable and which will you need to calculate?
**Vin is constant (3.3 volts)** and **R1 is constant on the diagram (10 k ohm maximum)**
**R2 is not constant** and it is found with the formula **R2 = R1 ∗ Vout/(Vin − Vout)**
Vout is also not constant and we measure it with the ADC


**Prep Question 5** How can you use the formulas provided in the documentation to find the actual temperature? Provide a snippet to calculate the temperature of a single measurement step. In order to determine $ln(x)$ use `math.log(x)` (you will need to import the math library for this to work.)
T =
1/(1/T0 + ln(R/R0 )/B)
In this formula the constants are:
R 0 Resistance provided at T0 10 kΩ
T 0 Reference Temperature in Kelvin(K) 298.15K
B Thermal Index 3950
**T = 1/(1/298.15k + ln(R/10 kΩ )/3950)**
Now the only missing variable is R, which is R2 in the resistor diviser: R2 = R1 ∗ Vout/(Vin − Vout)
## Exploration Questions

**Exploration Question 1** You are being asked to have the thermostat control fans to cool your house. The fans use direct drive motors to change their rotations per minute, which means higher voltage results in more rotations per minute. Describe how you could control the rotations per minute of the fans from the raspberry pi. You may provide code snippets to support your response.

The amount of rotation per minute is correspondant to the amount of voltage the motor takes in per minute.
So to control the amount of rotation i would need to be able to control the voltage i send to the motor. I think we can simulate this using pulse width modulation.
By controlling the duty cycle and repeately turning the signal on vs off in each cycle, it will also control the amount of voltage sent per minute


**Exploration Question 2** You are being tasked to connect the device to the internet and allow users to set desired temperature from a remote device. Describe at a high level how you could add this functionality

It would look something like: connecting the raspberry pi device to your wifi and having a website or app that communicates to the rpi device through internet (maybe using it's ip address)
The website or app would be keeping track of the current temperature and also set a desired temperature, and it would send it to the rpi device through a protocol (maybe through https)


## Credits

Cite external sources
