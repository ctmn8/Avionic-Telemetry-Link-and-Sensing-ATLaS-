# ATLaS

**Avionic Telemetry Link and Sensing** is a through-hole flight computer I'm building for my NAR Level 1 rocket. It logs flight data, tracks the rocket by GPS, and sends telemetry to the ground over LoRa.

[![License: CC BY-NC-SA 4.0](https://img.shields.io/badge/License-CC%20BY--NC--SA%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by-nc-sa/4.0/)

| Top | Bottom |
| --- | --- |
| ![ATLaS v1.1, top side](docs/ATLaS-v1.1-top.png) | ![ATLaS v1.1, bottom side](docs/ATLaS-v1.1-bottom.png) |

*ATLaS v1.1, 76 × 156 mm. The outlines on the top side show where each plug-in module sits.*

## Features

- ESP32 DevKit (30-pin, USB-C) on female sockets, so it can be unplugged and reprogrammed
- Adafruit RFM95W LoRa radio, 915 MHz, with a U.FL antenna connector (J5 and J5B)
- BME280 barometer / temperature / humidity sensor
- MPU-6050 accelerometer and gyro (GY-521 module)
- QMC5883P magnetometer (Adafruit #6388), wired off the board
- GT-U7 GPS module (Neo-6M class)
- microSD card breakout (Adafruit #4682) for flight logging
- Powered by a single 1S LiPo through a JST-PH connector, with an arming header in series
- Pololu S7V8F3 buck-boost regulator for a steady 3.3 V as the cell drops from 4.2 V to 3.0 V
- Battery voltage reading on an ADC pin, a status LED, and a footprint for an optional buzzer
- Everything is through-hole and hand-solderable, with no surface-mount parts
- 76 × 156 mm, two layers, with mounting holes and zip-tie holes for a plywood sled in a 4 inch (98 mm) avionics bay

## Contents

- [Parts](#parts)
- [Ordering the board](#ordering-the-board)
- [Pictures and the dry-fit print](#pictures-and-the-dry-fit-print)
- [Power](#power)
- [ESP32 sockets](#esp32-sockets)
- [Other headers](#other-headers)
- [Optional parts](#optional-parts)
- [Battery reading and LED](#battery-reading-and-led)
- [Firmware](#firmware)
- [Fit in the avionics bay](#fit-in-the-avionics-bay)
- [Module outlines](#module-outlines)
- [Silkscreen labels and holes](#silkscreen-labels-and-holes)
- [Check these before you solder](#check-these-before-you-solder)
- [Repository layout](#repository-layout)
- [Status](#status)
- [License](#license)

## Parts

The full list, with footprints and notes, is in [`BOM.csv`](BOM.csv). The main parts are:

| Part | What I used |
| --- | --- |
| Microcontroller | ESP32-WROOM-32 DevKit, 30-pin USB-C style (DORHEA), plugged into two 1x15 sockets 25.4 mm apart |
| Radio | Adafruit RFM95W LoRa breakout, 915 MHz, #3072 |
| Barometer | 6-pin BME280 module (CSB tied high and SDO tied low on the board, I2C address 0x76) |
| IMU | GY-521 MPU-6050 module (address 0x68) |
| Magnetometer | Adafruit QMC5883P, #6388 (address 0x2C) |
| GPS | GT-U7 module, 5-pin header |
| Storage | Adafruit microSD breakout, #4682 |
| Regulator | Pololu S7V8F3 3.3 V buck-boost, #2122 |
| Battery | 1S LiPo with a JST-PH connector (pin 1 is positive) |
| Other | 1N5817 Schottky diode, 4 × 10 µF electrolytic capacitors, 2 × 4.7 k and 2 × 100 k resistors, 470 Ω resistor, 3 mm LED, 2-pin arming header, headers and sockets |

## Ordering the board

Upload [`gerbers/ATLaS-v1.1-JLCPCB.zip`](gerbers/ATLaS-v1.1-JLCPCB.zip) to a board house such as JLCPCB. It holds front and back copper, both solder masks, the silkscreens, the board outline, the plated and non-plated drill files, and the job file. The loose files are also in [`gerbers/`](gerbers/).

- 2 layers
- 76.0 × 156.0 mm
- 1.6 mm thick, standard FR-4
- 225 holes in total: 211 plated (82 of them are 0.3 mm vias) and 14 non-plated (four 3.2 mm M3 mounting holes and ten 3.0 mm zip-tie holes)
- The back copper is a solid ground pour, with a window over the DevKit antenna

The board is designed in KiCad 10. Open `ATLaS.kicad_pro` to edit it.

## Pictures and the dry-fit print

Top layout with the silkscreen labels:

![ATLaS v1.1 top layout with silkscreen labels](docs/ATLaS-v1.1-board.png)

| Top, flat view | Bottom, flat view |
| --- | --- |
| ![ATLaS v1.1 top layer plot](docs/ATLaS-v1.1-top-2d.png) | ![ATLaS v1.1 bottom layer plot](docs/ATLaS-v1.1-bottom-2d.png) |

The flat top view includes the fabrication and courtyard outlines. The flat bottom view shows the back copper.

[`docs/ATLaS-v1.1-dryfit.pdf`](docs/ATLaS-v1.1-dryfit.pdf) is a 1:1 drawing on US Letter paper, in the true top view, with the battery end at the top of the page and USB-C on the left edge. Print it at actual size (100 percent, not "fit to page"), then set your modules and headers on it to check that they fit before you solder anything. The scale bar is 100 mm and the check square is 20 mm, so measure them first. The filled pad on each header is pin 1. [`tools/dryfit_sheet.py`](tools/dryfit_sheet.py) regenerates the sheet from the board file.

## Power

```
JST pin 1 (+) -- arm header -- VBAT_ARMED -- 1N5817 (band toward U7) -- S7V8F3 VIN and SHDN
VBAT_ARMED -------- J9 pin 1, and the top of the battery divider
J9 pin 2 ---------- GT-U7 VCC only
J9 pin 3 ---------- DevKit VIN (USB 5 V when the DevKit is on USB)
JST pin 2 --------- GND
S7V8F3 VOUT ------- +3.3 V, tied to the DevKit 3V3 pin, sensors, radio, SD
```

- A 1S LiPo is 3.0 to 4.2 V, which is too low for a plain 3.3 V linear regulator, so the S7V8F3 (2.7 to 11.8 V in) bucks and boosts. SHDN is tied to VIN, so the regulator is on whenever the battery is armed.
- The arming header is in series with battery positive. A 1N5817 follows it (band toward the regulator), so a backwards pack does not power the board.
- The 3.3 V rail is tied to the DevKit 3V3 pin. That means USB alone powers the ESP32, sensors, radio and microSD through the DevKit's own regulator. **Never use USB and the armed battery at the same time.** The silkscreen says `USB OR BATT, NOT BOTH`.
- The GPS is powered separately from J9 (silkscreen `GPS PWR`). Fit one jumper:
  - Pins 1-2, flight: GPS VCC comes from the armed battery, about 3.7 to 4.2 V on a 1S pack.
  - Pins 2-3, USB bench testing: GPS VCC comes from the DevKit VIN pin (USB 5 V). Take this jumper off before you arm the battery.
  - Never fit both jumpers.
- The GT-U7 needs 3.6 to 5 V and its onboard regulator drives its UART pins, so TXD and RXD stay at 3.3 V logic. On my bench it would not produce NMEA sentences from the 3.3 V rail, which is why it has its own supply.
- The Schottky drops about 0.3 to 0.45 V and the S7V8F3 needs at least 2.7 V at VIN, so keep the pack above roughly 3.1 to 3.2 V under load. That is fine for a short flight, but it isn't a proper low-voltage cutoff.
- The S7V8F3 is rated for 500 mA to 1 A ([Pololu #2122](https://www.pololu.com/product/2122)). Rough peaks on the 3.3 V rail, not all at once: ESP32 Wi-Fi transmit about 240 mA, RFM95W at +20 dBm about 120 mA (Adafruit suggests budgeting 150 mA), microSD writes about 50 to 100 mA. The GPS runs from the battery side, ahead of the regulator.
- Capacitors: C1 and C2 are 10 µF on the regulator input and output, C3 and C4 are 10 µF on the 3.3 V rail. On each electrolytic, the stripe is negative and the square pad is positive.

## ESP32 sockets

Hold the board with the battery end toward you, which is the same view as the dry-fit sheet. The DevKit lies across the middle with its USB-C plug at the left edge and its antenna pointing right. Plug it in with the component side up.

- The upper socket (JER, toward the battery) carries EN to VIN.
- The lower socket (JEL, toward the GPS) carries GPIO23 to 3V3.
- VIN is the left pin of the upper socket and 3V3 is the left pin of the lower socket, so 3V3 can't land on VIN. GND is the next pin to the right on both.
- The sockets are 25.4 mm (1.00 in) apart. Some DevKits are sold with 22.86 mm (0.9 in) row spacing, and those will not fit. The silkscreen beside the DevKit says `25.4mm ROWS`.

| Battery side (JER) | GPIO | Net | GPS side (JEL) | GPIO | Net |
| --- | --- | --- | --- | --- | --- |
| 1 EN | EN | open | 1 | 23 | MOSI |
| 2 VP | 36 | open | 2 | 22 | SCL |
| 3 VN | 39 | J11 pin 2 | 3 TX0 | 1 | open |
| 4 | 34 | SD_DET | 4 RX0 | 3 | open |
| 5 | 35 | VBAT_ADC | 5 | 21 | SDA |
| 6 | 32 | IMU_INT | 6 | 19 | MISO |
| 7 | 33 | SD_CS | 7 | 18 | SCK |
| 8 | 25 | LORA_IRQ | 8 | 5 | open |
| 9 | 26 | LORA_RST | 9 TX2 | 17 | GPS_RX |
| 10 | 27 | LORA_CS | 10 RX2 | 16 | GPS_TX |
| 11 | 14 | open | 11 | 4 | LED |
| 12 | 12 | open | 12 | 2 | open |
| 13 | 13 | BUZZ, optional | 13 | 15 | open |
| 14 | GND | GND | 14 | GND | GND |
| 15 | VIN | J9 pin 3 | 15 | 3V3 | +3.3 V |

Notes on the ESP32 pins:

- GPIO34 and GPIO35 are input-only and have no internal pull-up or pull-down. Card detect (GPIO34) and the battery reading (GPIO35) are both inputs. Don't call `pinMode(34, INPUT_PULLUP)`. The microSD breakout already pulls detect up.
- GPIO0, 2, 5, 12 and 15 are strapping pins and are all left open here. GPIO12 must not be pulled high at boot or the module will not start. Nothing on this board pulls it high.
- The pin next to VIN on the upper socket (pin 13) goes to the optional buzzer circuit. On some DevKits that pin is GPIO13 and on others it is ground. See [Optional parts](#optional-parts).

## Other headers

**LoRa, J5 and J5B** (Adafruit #3072). J5, starting at the end nearer the ESP32: VIN (+3.3 V), GND, EN (+3.3 V), G0, SCK, MISO, MOSI, CS, RST. J5B is the DIO1 to DIO5 row and is not connected; the two rows are 25.4 mm apart. CS is GPIO27, G0 (DIO0) is GPIO25, RST is GPIO26, and SPI is GPIO18 (SCK), GPIO19 (MISO), GPIO23 (MOSI). The U.FL connector faces the right edge of the board. RST is active low, and the breakout pulls it up, so the radio runs when GPIO26 is released. To reset it, pulse RST low for at least 100 µs, release it, and wait 5 ms (HopeRF RFM95W datasheet).

**microSD, J6** (Adafruit #4682). Pin 1 is the end of the header toward the DevKit, and the card slot faces the left edge. From pin 1 toward the battery: 3V, GND, CLK, SO (MISO), SI (MOSI), CS, D1, DAT2, DET. D1 and DAT2 are open. CS is GPIO33 and DET is GPIO34. It shares the SPI bus with the radio and has its own chip select. **Power it from 3.3 V only.** 5 V or the raw LiPo will destroy the card.

**GPS, J4.** Pin 1 is toward the battery, in the order printed on this GT-U7: PPS, TXD, RXD, GND, VCC. Module TXD goes to ESP32 GPIO16 (RX2) and module RXD comes from GPIO17 (TX2). The wires cross on purpose. VCC comes only from J9 pin 2 (silkscreen `VCC FROM J9`), taken ahead of the diode because the module needs at least 3.6 V.

**Magnetometer, J8** (silkscreen `MAG 6388`). Pins are VIN/3V3, GND, SCL, SDA, matching the Adafruit #6388 wiring. The module is wired to this header with jumper wires and sits off the board, a few centimeters away from the radio if possible, because LoRa transmit can disturb the heading. Don't use the breakout's 3Vo hole, which is an output.

**I2C.** R1 (SCL, GPIO22) and R2 (SDA, GPIO21) are 4.7 k pull-ups to 3.3 V. J10 is a spare 4-pin I2C header (3V3, GND, SDA, SCL) on the same bus as the BME280, MPU-6050 and magnetometer.

**J11** (silkscreen `1 PPS`, `2 39`, `3 DRDY`). Pin 1 is GPS PPS, pin 2 is GPIO39 and pin 3 is a magnetometer DRDY landing. Fit one jumper: pins 1-2 to bring the GPS time pulse to GPIO39, or pins 2-3 for DRDY. The #6388 doesn't break DRDY out, so leave pin 3 empty with that module. GPIO39 is input-only, which suits either signal.

**J12** (silkscreen `TEST`): 3.3 V, GND, VBAT (after the arm header), and the DevKit VIN pin.

**BME280, J2:** +3.3 V, GND, SCL, SDA, CSB (+3.3 V), SDO (GND), which gives I2C address 0x76. This is the usual 6-pin GY-BME280 order. A 4-pin module has CSB and SDO tied on the module, so leave those two socket pins empty. The Adafruit BME280 has a different 7-pin header and won't fit.

**MPU-6050, J3:** +3.3 V, GND, SCL, SDA, XDA (open), XCL (open), AD0 (GND), INT. This is the usual GY-521 order, and AD0 low gives address 0x68. Some clones print the pins in a different order, so read your module.

## Optional parts

These footprints are on the board and are marked `OPTIONAL` on the silkscreen. They aren't fitted, and the board works without them.

- **Buzzer.** BZ1 is a 2-pin header for a 3 V active buzzer (pin 1 is 3.3 V). Q1 is a 2N3904 switching it, with R6 (1 k) from GPIO13 to the base. Add them only after checking that the DevKit pin next to VIN really is GPIO13 and not ground. With the parts left off, that pin is harmless either way.
- **C5.** A 100 nF capacitor from GPIO35 to ground, in parallel with R4. Leave it off unless the battery reading is noisy.

## Battery reading and LED

The divider is two 100 k resistors: armed battery to GPIO35, and GPIO35 to ground. It sits before the Schottky, so the reading is the cell voltage and falls to about 0 V when the board is disarmed.

```
Vbat = ADC voltage * 2.00
```

A full 4.2 V cell reads 2.10 V at the pin and 3.0 V reads 1.50 V, both inside the 150 to 2450 mV range that ESP-IDF quotes for 11 dB attenuation. GPIO35 is on ADC1, which keeps working while Wi-Fi is on. GPIO4 drives the status LED through 470 Ω and is on when the pin is high.

## Firmware

There is no firmware in this repository yet. These are the pin assignments for Arduino-ESP32. Pass the UART2 pins explicitly: Core 3.x defaults `Serial2` to GPIO4 and GPIO25, which are the LED and the LoRa interrupt on this board.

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

## Fit in the avionics bay

The board is sized for a 4 inch (98 mm) electronics bay with the board on a plywood sled:

- **Width, 76 mm.** A 98 mm tube has room for a board up to about 88 mm (3.5 in) once it is on a sled. 76 mm leaves margin for the sled and the tube wall.
- **Length, 156 mm.** A typical 8 inch (203 mm) 98 mm coupler with a stop ring about 1/4 inch in from each end leaves roughly 190 mm of clear sled length, so a 156 mm board leaves roughly 30 mm to spare.
- **Mounting.** Four M3 holes (3.2 mm) at (5, 5), (71, 5), (5, 151) and (71, 151) mm from the battery-end corner. Ten more 3 mm holes are for zip ties; they're listed [below](#silkscreen-labels-and-holes).

These are figures from the kit and coupler listings, not measurements of my own bay. Measure your bay's inside length and the gap between the all-thread rods before relying on them. The LOC EB-214 is a lighter 54 mm bay and is too small for this board.

## Module outlines

Every plug-in module is drawn on the board at its real size, on the fabrication layer, courtyard and silkscreen. Nothing else sits inside those outlines, and the modules plug into female headers about 8.5 mm tall. The DevKit antenna keepout is the last 6.6 mm of the module (x = 45.4 to 52.0 mm, y = 76.0 to 104.5 mm), with no copper, tracks or parts. USB-C is at the left edge so a right-angle plug can hang off the board.

| Module | Outline drawn | Source |
| --- | --- | --- |
| U1 ESP32 | 52.0 × 28.5 mm, USB end at the left edge | 30-pin USB-C DevKit listings are 52 × 28 mm and 52 × 28.5 mm |
| U2 LoRa | 29 × 25 mm | Adafruit RFM95W #3072, 29 × 25 × 4 mm. U.FL is outboard of the 5-pin row |
| U3 microSD | 25.4 × 22.8 mm | Adafruit #4682 |
| U4 IMU | 21.2 × 16.4 mm | Common GY-521, excluding the pins |
| U5 BME280 | 15.5 × 11.8 mm | Common 6-pin mini module |
| U6 GPS | 27.6 × 26.6 mm | GT-U7 PCB. The ceramic patch antenna is separate, on a U.FL lead |
| U7 regulator | 17.1 × 12.0 mm | Pololu S7V8F3 #2122 courtyard |
| J8 compass | header only | The QMC5883P is wired off the board |

## Silkscreen labels and holes

Silkscreen text is 1.0 mm high with a 0.15 mm stroke. Polarity marks: electrolytic `+` is the square pad, the diode band is marked `K` toward the regulator, and the battery connector has `+` and `-`.

| Code | Part | Value | Orientation / notes |
| --- | --- | --- | --- |
| U1 | ESP32 DevKit (JEL, JER) | 30-pin USB-C | Component side up, USB at the left edge, antenna pointing right |
| U2 | Adafruit RFM95W #3072 | 915 MHz LoRa | 9-pin header on the left, pin 1 toward the ESP32. U.FL at the right edge |
| U3 | Adafruit microSD #4682 | | Card slot faces the left edge. Pin 1 (3V) is toward the DevKit |
| U4 | GY-521 MPU-6050 | | Pin 1 (+3.3 V) toward the battery |
| U5 | 6-pin BME280 | | Pin 1 (+3.3 V) toward the battery |
| U6 | GT-U7 | | Pin 1 (PPS) toward the battery, then TXD, RXD, GND, VCC |
| U7 | Pololu S7V8F3 #2122 | 3.3 V | Pin 1 is SHDN, then VIN, GND, VOUT. Match your module's labels |
| J1 BAT | JST PH | | Pin 1 is +. The plug leaves the battery edge |
| J_ARM (J7) | Arm header | | Pin 1, toward the battery, is battery positive |
| D1 | 1N5817 | | Band toward the regulator |
| D2 | LED | 3 mm | Flat side and cathode to ground |
| R1, R2 | I2C pull-ups | 4.7 k | To 3.3 V |
| R3, R4 | Battery divider | 100 k | Armed battery to GPIO35, GPIO35 to ground |
| R5 | LED resistor | 470 Ω | |
| C1 to C4 | Electrolytic | 10 µF | `+` is the square pad |
| J8 | QMC5883P #6388 | | Silkscreen `MAG 6388`. Off-board |
| J9 | GPS power | | 1-2 flight, 2-3 USB bench. One jumper |
| J10 | Spare I2C | | 3V3, GND, SDA, SCL |
| J11 | PPS or DRDY | | One jumper |
| J12 | Test header | | 3V3, GND, VBAT, DevKit VIN |
| Q1, R6, BZ1, C5 | Optional buzzer circuit and filter | | Not fitted |

Mounting and zip-tie holes, measured from the battery-end corner:

| Code | Use | Size | Position (x, y) mm |
| --- | --- | --- | --- |
| H1 to H4 | M3 mounting holes | 3.2 mm | (5, 5), (71, 5), (5, 151), (71, 151) |
| T1, T2, T8 | DevKit zip ties | 3 mm | (16, 67), (34, 67), (50, 67) |
| T3, T4 | GPS zip ties | 3 mm | (16, 148), (30, 148) |
| T5, T6 | LoRa zip ties | 3 mm | (48, 148), (62, 148) |
| T7 | Battery strain relief | 3 mm | (27, 13), beside J1 |
| T9, T10 | Extra zip ties | 3 mm | (72, 52) at the right edge, (6, 16) at the battery-end left corner |

## Check these before you solder

Everything here was checked against vendor drawings and product pages, not against every physical part. Check yours.

- **ESP32 pin order** is the common 30-pin clone. Read the silkscreen on your board. If GND isn't the pin next to VIN and the pin next to 3V3, the sockets don't match and you shouldn't solder.
- **Row spacing** must be 25.4 mm. There is no second set of holes for 22.86 mm DevKits.
- **JST polarity.** Pin 1 is positive by the Adafruit and SparkFun convention. Beep out the red wire to the + pad before you connect a battery.
- **Pololu S7V8F3 pin order** (SHDN, VIN, GND, VOUT) comes from the product text and drawing. Match the labels on the bottom of the module. Backwards, the regulator is destroyed.
- **GT-U7.** This is the 5-pin version: PPS, TXD, RXD, GND, VCC, with pin 1 toward the battery. Confirm your header reads in that order, and confirm you get NMEA with the flight jumper on.
- **DevKit orientation.** Component side up, USB at the left edge, antenna pointing right. VIN should meet the left pin of the battery-side socket and 3V3 the left pin of the GPS-side socket.
- **microSD.** The slot should face the left edge, not the IMU. Pin 1 is toward the DevKit.
- **Buzzer.** Confirm the pin next to VIN is GPIO13, not ground, before fitting any of it.
- **Power.** The regulator keeps driving 3.3 V while enabled, so USB plus an armed battery means two supplies on the same rail. Don't do both. USB alone doesn't power the GPS unless J9 pins 2-3 are jumpered.

## Repository layout

```
ATLaS.kicad_pro / .kicad_sch / .kicad_pcb   KiCad 10 project
libs/                                        project symbol and footprint libraries
BOM.csv                                      parts list
gerbers/                                     fabrication files and the JLCPCB zip
docs/                                        board pictures and the dry-fit print
tools/dryfit_sheet.py                        script that draws the dry-fit sheet
images/v1.0/                                 screenshots of the first revision (v1.0)
```

## Status

- **v1.1** is the current board design. The boards were ordered from JLCPCB in December 2026.
- A NAR Level 1 flight test is still to come.
- Firmware has not been written yet.
- Revision 1.0 is the earlier commit `v1 (document transfer)`, with screenshots in [`images/v1.0/`](images/v1.0/).

## License

ATLaS is licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). You're free to build, modify and share it for non-commercial use with credit; derivatives must use the same license. For commercial use, contact me.

[![CC BY-NC-SA 4.0](https://img.shields.io/badge/License-CC%20BY--NC--SA%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by-nc-sa/4.0/)

Copyright (c) 2026 Collin Thomson. The full license text is in [`LICENSE`](LICENSE).
