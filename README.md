# 420-540-DW1: DawsThermoStat

## Design Decisions
Use this space to document any design decisions

## Prep Questions

### ADC Questions

**Prep Question 1** Using the address byte description as a guide. How many ADS7830 devices could be connected to the same circuit?

**Prep Question 2** Based on the documentation and the circuit diagram provided, what I2C address should you use to connect to the ADS7830 used in the circuit.

**Prep Question 3** Based on the documentation and the circuit diagram provided, what command byte will you use to read the thermistor's value? what comand byte will you use to read the potentiometer's value? The device is operating in Single Ended Mode, with Internal Reference OFF and the Analogue Digital Converter ON.

### Thermistor Questions
**Prep Question 4** Using the Circuit Diagram as a reference: Which of the values Vin, R1, R2 and Vout are constant in the resisistive divider? For the constants, what are their values. For those that aren't constant, which are measurable and which will you need to calculate?

**Prep Question 5** How can you use the formulas provided in the documentation to find the actual temperature? Provide a snippet to calculate the temperature of a single measurement step. In order to determine $ln(x)$ use `math.log(x)` (you will need to import the math library for this to work.)

## Exploration Questions

**Exploration Question 1** You are being asked to have the thermostat control fans to cool your house. The fans use direct drive motors to change their rotations per minute, which means higher voltage results in more rotations per minute. Describe how you could control the rotations per minute of the fans from the raspberry pi. You may provide code snippets to support your response.

**Exploration Question 2** You are being tasked to connect the device to the internet and allow users to set desired temperature from a remote device. Describe at a high level how you could add this functionality


## Credits

Cite external sources
