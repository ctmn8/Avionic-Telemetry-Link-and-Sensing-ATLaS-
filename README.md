# ATLaS

Avionic Telemetry Link and Sensing. A through-hole flight computer for a NAR L1 rocket: ESP32, 915 MHz LoRa, GPS, barometer, IMU, magnetometer, and a microSD card.

Revision 1.1 is the current board. Revision 1.0 is the previous commit (`v1 (document transfer)`). Screenshots of that revision are in `images/v1.0/`.

The board is 40.0 mm wide and 200.0 mm long, 1.6 mm thick, two layers. The width still fits a 98 mm (4 inch) airframe electronics bay. The length does not fit a 6 inch coupler. An 8 inch (203 mm) coupler is only 3 mm longer than the board, so measure the coupler before you order. Four M3 holes are inset from the corners.

## What changed in 1.1

- The ESP32 footprint is two 1x15 female sockets, 25.4 mm apart, for a 30-pin DORHEA-style USB-C DevKit. The old 1x15 pair was a 38-pin DevKitC and will not take this board. Pin 1 (EN, antenna end) is toward the LoRa module. The USB end is toward the battery.
- LoRa is the Adafruit RFM95W #3072 footprint: a 1x9 row and a 1x5 row, 25.4 mm apart. The U.FL connector faces the top of the board. DIO1 through DIO5 are not connected.
- The microSD socket is the Adafruit #4682 1x9 header. It shares VSPI with the radio and has its own chip select. Card-detect goes to GPIO34.
- The +5 V net is gone. Nothing on this board makes 5 V, and the old SD pin 1 was tied to a +5 V flag that no regulator drove.
- The regulator is a Pololu S7V8F3 #2122 instead of an LD1117V33. A 1S LiPo is 3.0–4.2 V, which is below what a 3.3 V linear regulator can drop. The S7V8F3 bucks and boosts from 2.7–11.8 V. SHDN is tied to VIN, so the regulator stays on whenever the battery is armed. The footprint includes the SHDN hole.
- The battery connector is the same JST-PH. Pin 1 is positive (red), pin 2 is ground. An arming header is in series with battery positive. A 1N5817 is in series after the switch, band toward the regulator, so a backwards pack does not power the board and the cell cannot be charged backwards through the regulator.
- The ESP32 VIN pin is not connected. Flight power is the regulator's 3.3 V into the DevKit 3V3 pin and into every sensor. USB can power the ESP32 for programming with the arm switch open. Do not close the arm switch while USB is plugged in. Both the DevKit regulator and the Pololu would drive 3.3 V.
- GPS is a 4-pin header (the old footprint was a 1x6). It runs from 3.3 V on UART2.
- A 4-pin header was added for the Adafruit QMC5883P #6388, at the opposite end of the board from the regulator and the battery.
- The BME280 and MPU-6050 headers, and the 4.7 k I2C pull-ups, are unchanged in function.
- A battery divider feeds GPIO35 from the armed battery, before the Schottky. A GPIO4 LED shows status. Both are optional to populate.

## Power

```
JST pin 1 (+) -- arm header -- 1N5817 (band toward U1) -- S7V8F3 VIN and SHDN
JST pin 2 --------- GND
S7V8F3 VOUT ------- +3.3 V (ESP32 3V3 pin, sensors, radio, SD, GPS)
ESP32 VIN pin ----- not connected
```

Silk on the board says `USB OR BATTERY, NOT BOTH`. Programming: arm switch open, USB only. The sensors are unpowered until the switch is closed. Bench test of the sensors: USB unplugged, battery armed.

The Schottky drops about 0.3–0.45 V. The S7V8F3 needs at least 2.7 V at VIN, so keep the pack above about 3.1–3.2 V under load. That is fine for a short L1 flight. It is not a full-discharge cutoff.

C1 is 10 µF on the regulator input. C2 is 10 µF on the regulator output. C3 is near the radio and SD card. C4 is near the ESP32. The striped side of each electrolytic is negative. The long lead is positive, and that lead is the square pad.

## ESP32 sockets

Looking at the board with the antenna end up, the left socket is JEL and the right socket is JER. This is the common 30-pin clone pinout (VIN at the bottom of the left header, 3V3 at the bottom of the right header, GND on both headers one pin above that). It is not the Random Nerd Tutorials drawing, which puts 3V3 and VIN at the antenna end.

One listing claims the two rows are 0.9 in (22.86 mm) apart. This board is 25.4 mm, which matches boards measured at 1.00 in. Measure your DevKit before you solder the sockets. A 22.86 mm pair of sockets will not fit a 25.4 mm module, and the reverse is also true.

Do not connect the pin next to VIN (left pin 13). On some boards that pin is GPIO13 and on others it is ground. Ground is left pin 14 and right pin 14 only. If the pin next to VIN or the pin next to 3V3 is not labeled GND, stop and do not solder.

| Left (JEL), antenna to USB | GPIO | Net | Right (JER), antenna to USB | GPIO | Net |
| --- | --- | --- | --- | --- | --- |
| 1 EN | EN | open | 1 | 23 | MOSI |
| 2 VP | 36 | open | 2 | 22 | SCL |
| 3 VN | 39 | open | 3 TX0 | 1 | open |
| 4 | 34 | SD_DET | 4 RX0 | 3 | open |
| 5 | 35 | VBAT_ADC | 5 | 21 | SDA |
| 6 | 32 | IMU_INT | 6 | 19 | MISO |
| 7 | 33 | SD_CS | 7 | 18 | SCK |
| 8 | 25 | LORA_IRQ | 8 | 5 | open |
| 9 | 26 | LORA_RST | 9 TX2 | 17 | GPS_RX |
| 10 | 27 | LORA_CS | 10 RX2 | 16 | GPS_TX |
| 11 | 14 | open | 11 | 4 | LED |
| 12 | 12 | open | 12 | 2 | open |
| 13 | 13 | open | 13 | 15 | open |
| 14 | GND | GND | 14 | GND | GND |
| 15 | VIN | open | 15 | 3V3 | +3.3 V |

GPIO0, GPIO2, GPIO5, GPIO12, and GPIO15 are left open. Those pins strap the boot mode or glitch at reset. GPIO6 through GPIO11 are inside the module.

## Other headers

LoRa J5, left to right, antenna end of the board: VIN (+3.3 V), GND, EN (+3.3 V), G0, SCK, MISO, MOSI, CS, RST. J5B is DIO1–DIO5 and is not connected. RST is active high on this breakout: the radio stays in reset until GPIO26 drives it low. GPIO26 is high-impedance at boot, and the breakout pulls RST up, so the radio stays in reset until the sketch starts.

microSD J6, pin 1 at the bottom of that header: 3V, GND, CLK, SO (MISO), SI (MOSI), CS, D1, DAT2, DET. D1 and DAT2 are open. DET is low when no card is installed and high (the breakout pulls it up) when a card is in. Power this header from 3.3 V only. 5 V or the raw LiPo will destroy the card.

GPS J4: VCC (+3.3 V), GND, TX, RX. TX on the module is an output and goes to ESP32 GPIO16. RX on the module goes to GPIO17. Some GT-U7 boards are 5-pin and have a PPS pin; this header is the 4-pin order. Some clones want 3.6 V minimum. 3.3 V cannot overvoltage the GPS. If a board never gets a fix on 3.3 V, it is that variant. Do not feed the LiPo into VCC.

Magnetometer J8: +3.3 V, GND, SCL, SDA. The QMC5883P default address is 0x2C. Its own header is 5 pins, so use jumpers. LoRa transmit can disturb the heading; the sensor can sit a few centimeters off the board.

BME280 J2: +3.3 V, GND, SCL, SDA, CSB (+3.3 V), SDO (GND). That selects I2C address 0x76.

MPU-6050 J3: +3.3 V, GND, SCL, SDA, XDA (open), XCL (open), AD0 (GND), INT. Address 0x68.

## Battery reading and LED

The divider is 47 k from the armed battery to GPIO35, and 100 k from GPIO35 to ground. It is before the Schottky, so the reading is the cell voltage and it falls to about 0 V when disarmed.

```
Vbat = ADC voltage * 1.47
```

At 4.2 V the ADC node is about 2.86 V. At 3.0 V it is about 2.04 V. Use 11 dB attenuation (`ADC_ATTEN_DB_12`). GPIO4 drives the LED high through 470 ohm.

## Firmware

No sketch is in this repo. For Arduino-ESP32, pass the UART2 pins. Core 3.x defaults `Serial2` to GPIO4 and GPIO25 unless you pass them, and those pins are the LED and the LoRa interrupt on this board.

```cpp
#define PIN_SDA       21
#define PIN_SCL       22
#define PIN_MOSI      23
#define PIN_MISO      19
#define PIN_SCK       18
#define PIN_LORA_CS   27
#define PIN_LORA_RST  26
#define PIN_LORA_IRQ  25
#define PIN_SD_CS     33
#define PIN_SD_DET    34
#define PIN_GPS_RX    16   // ESP32 RX, listens to the GPS TX pin
#define PIN_GPS_TX    17   // ESP32 TX, drives the GPS RX pin
#define PIN_IMU_INT   32
#define PIN_VBAT      35
#define PIN_LED        4

#define I2C_BME280    0x76
#define I2C_MPU6050   0x68
#define I2C_QMC5883P  0x2C

Serial2.begin(9600, SERIAL_8N1, PIN_GPS_RX, PIN_GPS_TX);
```

Drive `PIN_LORA_RST` low before you talk to the RFM95W. Leave it high and the radio stays in reset.

## Fabrication

`gerbers/ATLaS-v1.1-JLCPCB.zip` is the set to upload: front and back copper, masks, silkscreens, the outline, plated and non-plated drills, and the job file. 2 layers, 1.6 mm, default FR-4. The back copper is a solid ground pour.

## Check these before you solder

These were checked against the vendor drawings and product pages, not against the physical parts in hand.

- ESP32 pin order is the common 30-pin clone. Read the silkscreen on your DORHEA board. If GND is not the pin next to VIN and the pin next to 3V3, the sockets do not match this board.
- Measure the distance between the two header rows. This board is 25.4 mm.
- JST pin 1 is positive by the Adafruit and SparkFun convention. Beep the red wire to the + pad before you connect a battery.
- Pololu pin order SHDN, VIN, GND, VOUT is from the product text and the isometric drawing, not from a dimensioned pin-name figure. Match the labels on the bottom of the module. Backwards, the regulator is destroyed.
- Some GT-U7 boards specify 3.6 V minimum. This board feeds them 3.3 V on purpose. Do not "fix" a no-fix board by wiring VCC to the LiPo.
- The S7V8F3 does not disconnect its output while it is enabled. USB and the armed battery will both drive 3.3 V. The rule is simply never to do both.
