Phase 4 – RuggedBoard Embedded Linux Applications (60 Hours)
============================================================

4.1 RB Setup & Toolchain – 4 hrs
--------------------------------
- Cross-compile hello world for ARM.
- Transfer binary via ``scp`` & run on RB.

4.2 GPIO Programming – 4 hrs
----------------------------
- Sysfs LED blink in C & Python.
- Switch input with debounce.

4.3 GPIO Peripherals – 6 hrs
----------------------------
- Keypad scanning.
- LCD.
- 7-segment display.
- IR & ultrasonic sensor.

4.4 UART Programming – 6 hrs
----------------------------
- Board-to-board UART data transfer.
- EM-18 RFID, GPS, GSM.

4.5 PWM Programming – 4 hrs
---------------------------
- Control SG90 servo motor.
- LED brightness control by varying Duty Cycle.

4.6 ADC Programming – 6 hrs
---------------------------
- LM35 temp sensor, LDR, soil sensor.
- LED brightness control using POT.
- **IoT:** Send ADC value to cloud via MQTT.

4.7 I²C Programming – 6 hrs
---------------------------
- LCD-I²C.
- DS1307 RTC.

4.8 IoT with UART/Wi-Fi (MQTT) – 6 hrs
--------------------------------------
- WE10 Wi-Fi module.
- Sending data to cloud with MQTT.

4.9 Smart Greenhouse Project – 8 hrs
------------------------------------
- Read temp/humidity from SHT25.
- Compare with threshold → control relay.
- **IoT version:** Push to cloud, receive control signals.

4.10 Modbus on RB – 6 hrs
-------------------------
- Control Modbus RTU relay.
- Read energy meter RS-485 & display on LCD.
- **IoT:** Send data to cloud via MQTT.