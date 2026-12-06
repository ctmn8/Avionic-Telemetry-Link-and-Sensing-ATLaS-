# ATLaS

Avionic Telemetry Link and Sensing. A through-hole flight computer for a NAR L1 rocket: ESP32, 915 MHz LoRa, GPS, barometer, IMU, magnetometer, and a microSD card.

Revision 1.1 is the current board. Revision 1.0 is the previous commit (`v1 (document transfer)`). Screenshots of that revision are in `images/v1.0/`.

The board is 76.0 mm wide and 156.0 mm long, 1.6 mm thick, two layers. The width is the short direction of the sled and the length runs from the battery end to the GPS end. 76 mm is the width that leaves clearance inside a 4 inch (98 mm) tube once the board is on a plywood sled. The hard limit is 88 mm, which is 3.5 inches, and 76 mm stays under that with room to spare. The length is 156 mm, inside the 140–160 mm range and shorter than the previous 185 mm board. The bay's inside length has not been measured yet, so treat 156 mm as the working length until that measurement is in hand. Four M3 holes (3.2 mm drill) are centered at (5, 5), (71, 5), (5, 151), and (71, 151) mm, measured from the battery-end corner. See "Bay length" and "Module outlines" below before ordering.

## What changed in 1.1

- The ESP32 footprint is two 1x15 female sockets, 25.4 mm apart, for a 30-pin DORHEA-style USB-C DevKit. The old 1x15 pair was a 38-pin DevKitC and will not take this board. The DevKit lies across the board. USB-C is at the left edge (x = 0), where a right-angle USB-C plug has room to hang off the board, and the antenna points toward the middle of the board, ending at x = 52 mm. Pin 1 of both sockets is the antenna end, at x = 43.78. The EN..VIN socket (JER) is the battery-side row, at y = 77.55. The GPIO23..3V3 socket (JEL) is the GPS-side row, at y = 102.95. On the true top view, with the battery at the top of the page, JER is the top row and JEL is the bottom row. EN and GPIO23 are the right-hand pins. VIN is the left end of JER and 3V3 is the left end of JEL, so an upright DevKit with the component side up, USB at the left edge, and the antenna pointing right lines up pin for pin. 3V3 does not land on VIN. The battery is at y = 0.
- LoRa is the Adafruit RFM95W #3072 footprint: a 1x9 row and a 1x5 row, 25.4 mm apart. The U.FL connector faces the right edge of the board. DIO1 through DIO5 are not connected.
- The microSD socket is the Adafruit #4682 1x9 header, turned 180 degrees so the card slot faces the board edge at x = 0. Pin 1 stays the 3V pin and is the end of that header toward the DevKit. It shares VSPI with the radio and has its own chip select. Card-detect goes to GPIO34.
- The +5 V net is gone. Nothing on this board makes 5 V, and the old SD pin 1 was tied to a +5 V flag that no regulator drove.
- The regulator is a Pololu S7V8F3 #2122 instead of an LD1117V33. A 1S LiPo is 3.0–4.2 V, which is below what a 3.3 V linear regulator can drop. The S7V8F3 bucks and boosts from 2.7–11.8 V. SHDN is tied to VIN, so the regulator stays on whenever the battery is armed. The footprint includes the SHDN hole.
- The battery connector is the same JST-PH. Pin 1 is positive (red), pin 2 is ground. An arming header is in series with battery positive. A 1N5817 is in series after the switch, band toward the regulator, so a backwards pack does not power the board and the cell cannot be charged backwards through the regulator.
- Flight power is the regulator's 3.3 V into the DevKit 3V3 pin and into the sensors, the radio, and the microSD. That 3V3 pin is tied to the board's 3.3 V rail, so USB alone does power those parts through the DevKit's onboard regulator. Do not close the arm switch while USB is plugged in. Both the DevKit regulator and the Pololu would drive 3.3 V.
- The DevKit VIN pin goes only to J9 pin 3. It is not tied to the battery and it is not tied to 3.3 V.
- GPS is a 5-pin header in the order on Collin's GT-U7: PPS, TXD, RXD, GND, VCC. TXD and RXD are UART2. VCC comes only from J9 pin 2. Jumper J9 pins 1-2 for the armed battery in flight. Jumper pins 2-3 to run the GPS from DevKit VIN on USB. One jumper only. PPS is brought to J11 pin 1 and is not tied to a GPIO. A jumper on J11 connects it to GPIO39.
- A second 4-pin I2C header, J10, carries 3V3, GND, SDA, SCL. It is the same bus as the sensors.
- J11 is a 3-pin header: pin 1 GPS PPS, pin 2 GPIO39, pin 3 magnetometer DRDY. One jumper selects PPS or DRDY. GPIO39 is input-only, which is what both signals need. Neither is hard-wired.
- J12 is a 4-pin test header: 3V3, GND, VBAT (after the arm header), and the DevKit VIN pin.
- An unpopulated buzzer circuit sits at the battery end: a 2-pin header for a 3 V active buzzer, a 2N3904, and a 1 k base resistor, driven by GPIO13. An unpopulated 100 nF capacitor sits from GPIO35 to ground. None of these are in the required parts list. The silk says OPTIONAL. Do not populate the buzzer unless the DevKit pin next to VIN really is GPIO13.
- A 4-pin header, silkscreen `MAG 6388`, is the Adafruit QMC5883P #6388. The compass module is wired off the board. Pin order is VIN/3V3, GND, SCL, SDA.
- The BME280 and MPU-6050 headers, and the 4.7 k I2C pull-ups, are unchanged in function.
- A battery divider feeds GPIO35 from the armed battery, before the Schottky. Both resistors are 100 k, so the scale is 2.00 and a full 4.2 V cell is 2.10 V at the pin. A GPIO4 LED shows status. Both are optional to populate.
- The outline is 76 × 156 mm. The extra width is what let the board get shorter than 185 mm without stacking parts. The length is still pending the bay measurement. See "Bay length".
- Ten 3 mm zip-tie holes. Three sit under the DevKit, two at the GPS end, two at the LoRa end, one is the battery strain relief beside J1, and two more sit at the right edge and the battery-end left corner.

## Power

```
JST pin 1 (+) -- arm header -- VBAT_ARMED -- 1N5817 (band toward U7) -- S7V8F3 VIN and SHDN
VBAT_ARMED -------- J9 pin 1, and the top of the battery divider
J9 pin 2 ---------- GT-U7 VCC only
J9 pin 3 ---------- DevKit VIN (USB 5 V when the DevKit is on USB)
JST pin 2 --------- GND
S7V8F3 VOUT ------- +3.3 V, tied to the DevKit 3V3 pin, sensors, radio, SD
```

J9 is a 3-pin header, silk `GPS PWR`. Fit one jumper.

- Pins 1-2: flight. GPS VCC is the armed battery, about 3.7–4.2 V on a 1S pack.
- Pins 2-3: bench, USB only. GPS VCC is the DevKit VIN pin. Take this jumper off before arming.
- Both jumpers at once ties the cell to USB 5 V. Do not do that.

Silk on the board says `USB OR BATT, NOT BOTH`. Programming and sensor checkout: arm switch open, USB only, J9 on pins 2-3 if the GPS should run. USB does power the sensors, the radio, and the microSD, because the DevKit 3V3 pin feeds the board's 3.3 V rail. USB does not power the GPS until that jumper is on. Do not arm the battery while USB is plugged in, and do not arm it with the bench jumper installed.

The Schottky drops about 0.3–0.45 V. The S7V8F3 needs at least 2.7 V at VIN, so keep the pack above about 3.1–3.2 V under load. That is fine for a short L1 flight. It is not a full-discharge cutoff.

C1 is 10 µF on the regulator input. C2 is 10 µF on the regulator output. C3 is 10 µF on 3.3 V, to the left of the LoRa module. C4 is 10 µF on 3.3 V, in the USB-cable gap on the right, not under the DevKit. There is no fifth electrolytic. The Adafruit radio breakout also has its own input capacitor. The striped side of each electrolytic is negative. The long lead is positive, and that lead is the square pad. The body is 5 mm across. None of them sit under a module.

The S7V8F3 is rated 500 mA to 1 A, and still over 500 mA when it is boosting ([Pololu #2122](https://www.pololu.com/product/2122)). A 3.7 V cell minus the Schottky is about 3.3 V at the regulator, so it is right on the buck/boost line. Rough peaks on the 3.3 V rail, not all at once: ESP32 Wi-Fi transmit about 240 mA (Espressif ESP32 datasheet), RFM95W at +20 dBm about 120 mA (HopeRF RFM95W datasheet; Adafruit says to budget 150 mA), microSD write about 50–100 mA. With the flight jumper on J9 (pins 1-2), the GT-U7 draws about 30–50 mA from the armed cell, ahead of the regulator, so it is not part of that sum. The bench jumper (pins 2-3) takes that current from USB instead. The 3.3 V peaks are still near the low end of the regulator's rating. A short L1 flight that is not transmitting and writing at the same instant is inside the rating. Do not add another radio.

## ESP32 sockets

Hold the board with the battery end toward you, which is the same way up as the true top view on the dry-fit sheet. The DevKit lies across the middle. Its USB-C plug is at the left edge and its antenna points to the right. The near socket, toward the battery, is JER (EN to VIN). The far socket, toward the GPS, is JEL (GPIO23 to 3V3). This is the common 30-pin clone pinout, placed so the module can sit component-side up. VIN is the left pin of the near socket and 3V3 is the left pin of the far socket. GND is one pin to the right of that on both sockets. Hold the DevKit with its component side up, its USB plug at the left edge, and its antenna pointing right. Every signal pin then meets the socket with the same name, and 3V3 does not land on VIN. It is not the Random Nerd Tutorials drawing, which puts 3V3 and VIN at the antenna end.

DevKit boards are sold with the two rows 25.4 mm (1.00 in) apart and with the rows 22.86 mm (0.9 in) apart. This board is 25.4 mm. The row spacing was measured on the DORHEA board this sled is built for. The silk beside the DevKit says `25.4mm` and `ROWS`. A 22.86 mm module will not fit.

GPIO34 and GPIO35 are input-only. They have no internal pull-up and no pull-down (Espressif ESP32 datasheet, pins GPIO34–GPIO39). Card detect on GPIO34 and the battery reading on GPIO35 are both inputs, which is what those pins can do. Do not call `pinMode(34, INPUT_PULLUP)`. The microSD breakout already pulls DET up.

GPIO0, GPIO2, GPIO5, GPIO12, and GPIO15 are the strapping pins. All five are open on this board. GPIO12 (MTDI) has an internal pull-down and must not be pulled high at boot, or the module selects 1.8 V flash and does not start (Espressif, strapping pins). Nothing on this board pulls it high. GPIO6 through GPIO11 are inside the module and are not on the headers.

The pin next to VIN (battery-side socket JER, pin 13) is wired to the optional buzzer. On some DevKit boards that pin is GPIO13 and on others it is ground. Leave the buzzer parts off unless that pin is marked GPIO13 on your board. Ground is pin 14 of each socket only. If the pin next to VIN or the pin next to 3V3 is not labeled the way this table says, stop and do not solder.

| Battery side (JER), antenna to USB | GPIO | Net | GPS side (JEL), antenna to USB | GPIO | Net |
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

## Other headers

LoRa J5, from the end nearer the ESP32 toward the GPS end: VIN (+3.3 V), GND, EN (+3.3 V), G0, SCK, MISO, MOSI, CS, RST. That is the Adafruit #3072 header order (their Eagle board JP3, and the learn-guide pinout). J5B is DIO1–DIO5 and is not connected. Rows are 25.4 mm apart. CS is GPIO27, G0/DIO0 is GPIO25, SPI is GPIO18 (SCK), GPIO19 (MISO), GPIO23 (MOSI). GPIO26 is wired to the RST pad.

RST is active low. The HopeRF RFM95/96/97/98W datasheet (section 7.2) calls the pin NRESET: leave it floating during power-on reset, and for a manual reset pull it low for 100 µs, release it, and wait 5 ms. The breakout pulls RST up, so with GPIO26 high-impedance at boot the radio is running, not held in reset. Adafruit's learn-guide pinout sentence says the opposite ("pulled high by default which is reset; pull low to turn on"). Their own RFM9x example does what the datasheet says: drive RST high to run, and pulse it low to reset. Follow the datasheet and the example, not that one sentence.

microSD J6 is turned so the card slot faces the left edge of the board (x = 0) instead of the IMU. Pin 1 is the end of the header toward the DevKit, on the right side of the module. From pin 1 toward the battery the order is 3V, GND, CLK, SO (MISO), SI (MOSI), CS, D1, DAT2, DET. That is the Adafruit #4682 header (their Eagle board and the learn-guide pinout). D1 and DAT2 are open. CS is GPIO33. DET is GPIO34. With no card, the breakout shorts DET to ground. With a card in, the breakout's 4.7 k pull-up takes DET high. GPIO34 cannot pull itself up, and this board does not add a second resistor. Power this header from 3.3 V only. 5 V or the raw LiPo will destroy the card.

GPS J4, pin 1 toward the battery: PPS, TXD, RXD, GND, VCC. That is the order printed on this GT-U7. TXD on the module is an output and goes to ESP32 GPIO16 (RX2). RXD on the module is an input and comes from GPIO17 (TX2). The wires cross on purpose. PPS is wired to J11 pin 1 and nowhere else. NMEA does not need it. To use the time pulse, jumper J11 pins 1-2, which lands PPS on GPIO39. GPIO39 is input-only and has no pull-up, which suits a pulse. Do not jumper pins 2-3 at the same time. That would tie PPS to the magnetometer's DRDY pin.

VCC is the net GPS_VCC, and it is connected only to J9 pin 2. It is not tied to 3.3 V and it is not tied straight to the battery. J9 pin 1 is VBAT_ARMED, battery positive after the arm header and on the anode of D1. On a 1S pack that is about 3.7–4.2 V with the flight jumper (pins 1-2) fitted. The 1N5817 drops about 0.3 V, so a 3.7 V pack is near 3.4 V on the cathode, under this module's 3.6 V minimum. That is why VCC is taken before the diode. The silk by the header says `VCC FROM J9`.

Bench testing of this GT-U7 showed an onboard 3.3 V regulator and a 3.6–5 V VCC spec. On the 3.3 V rail it produced no NMEA and the LED flickered. The module regulator is what the UART pins use, so TXD and RXD stay 3.3 V logic and are safe on GPIO16 and GPIO17. For a USB-only bench run, jumper J9 pins 2-3. That feeds DevKit VIN (USB 5 V) to the module and nothing else. Remove that jumper before arming. Do not jumper VIN to the GPS any other way, and do not fit both J9 jumpers.

Magnetometer J8, silk `MAG 6388`: VIN/3V3, GND, SCL, SDA. That matches the Adafruit #6388 wiring in the learn guide (VIN, GND, SCL, SDA; STEMMA colors red, black, yellow, blue). The breakout also has a 3Vo hole between VIN and GND on the board itself. 3Vo is a regulator output and is not on this header. Do not feed it. Use jumpers from J8 to VIN, GND, SCL, and SDA. Address 0x2C. The breakout has 10 k pull-ups of its own, in parallel with the 4.7 k on this board, which is fine. LoRa transmit can disturb the heading; the sensor can sit a few centimeters off the board.

I2C pull-ups are R1 (SCL, GPIO22) and R2 (SDA, GPIO21), both 4.7 k to 3.3 V.

J10 is a spare 4-pin I2C header in the order 3V3, GND, SDA, SCL. It is the same bus as J2, J3, and J8.

J11, silk `1 PPS`, `2 39`, `3 DRDY`: pin 1 is GPS PPS, pin 2 is GPIO39, pin 3 is the magnetometer DRDY wire. Fit one jumper, pins 1-2 or pins 2-3. The Adafruit #6388 learn guide brings out VIN, 3Vo, GND, SCL, and SDA, and its STEMMA cable is VIN, GND, SCL, SDA. It does not bring DRDY to a hole. Pin 3 is a landing for a module that does expose DRDY. On a #6388, leave pin 3 empty.

J12, silk `TEST`: pin 1 is 3.3 V, pin 2 is ground, pin 3 is VBAT after the arm header (the same node as J7 pin 2 and J9 pin 1), and pin 4 is the DevKit VIN pin.

## Optional parts

These footprints are on the board and marked OPTIONAL on the silk. They are not fitted, they are not in the required buy list, and the board works with them empty.

The buzzer is a 3 V active buzzer on BZ1, a 2-pin header at 2.54 mm. Pin 1 is 3.3 V and pin 2 goes to the collector of Q1, a 2N3904. R6 is 1 k from GPIO13 to the base. The emitter is ground. GPIO13 high turns the buzzer on. The 2N3904 flat side faces the way the silk shows, and the pins read E, B, C with the flat toward you. GPIO13 is the DevKit pin next to VIN. Some clone boards tie that pin to ground instead of GPIO13. Fit Q1, R6, and the buzzer only after checking that the pin is GPIO13. With the parts off, the pin is harmless either way.

C5 is 100 nF from GPIO35 to ground, in parallel with R4. It is a small filter on the battery reading. Leave it off unless the reading is noisy.

BME280 J2: +3.3 V, GND, SCL, SDA, CSB (+3.3 V), SDO (GND). That is the usual 6-pin GY-BME280 order and selects I2C address 0x76. A 4-pin module has CSB and SDO strapped on the module; leave those two socket pins empty. The Adafruit BME280 is a different, 7-pin header. Read the silkscreen.

MPU-6050 J3: +3.3 V, GND, SCL, SDA, XDA (open), XCL (open), AD0 (GND), INT. That is the usual GY-521 order. AD0 low selects 0x68. Some clones print the pins in a different order. Read the silkscreen.

## Battery reading and LED

The divider is 100 k from the armed battery to GPIO35, and 100 k from GPIO35 to ground. It is before the Schottky, so the reading is the cell voltage and it falls to about 0 V when disarmed.

```
Vbat = ADC voltage * 2.00
```

At 4.2 V the ADC node is 2.10 V. At 3.0 V it is 1.50 V. Both are inside the 150–2450 mV window that ESP-IDF quotes for 11 dB attenuation (`ADC_ATTEN_DB_11` / `ADC_ATTEN_DB_12`). The earlier 47 k / 100 k pair put a full cell at 2.86 V, which is under the 3.3 V pin limit but above that accurate window, so the top of the charge would read low. GPIO35 is ADC1 channel 7. ADC1 keeps working while Wi-Fi is on. ADC2 does not. GPIO4 drives the LED high through 470 ohm.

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

Reset the RFM95W by pulsing `PIN_LORA_RST` low for at least 100 µs, then drive it high (or switch the pin back to an input) and wait 5 ms before the first SPI transfer. Leaving the pin low holds the radio in reset. High, or released, is the running state.

## Bay length

LOC's EB-214 is not a 4 inch bay. The LOC electronics-bay page lists "Electronics Bay 2.14" (54 mm)" as a light bay that uses a 5.5 inch coupler, and "Electronics Bay 3.90" (98 mm)" as the 4 inch bay, 8 inches long. The matching coupler page lists the 3.90 inch (98 mm) coupler as 8 inches long. 5.5 inches is 140 mm, and the bulkheads eat both ends, so this board does not fit an EB-214. The board is sized for the 98 mm bay.

An 8 inch coupler is 203 mm outside. The Apogee 98 mm e-bay (kit 10560) glues a stop ring 1/4 inch (6.4 mm) in from each end of an AC-98 coupler, and the bulkheads sit against those rings, so the clear sled length is about 7.5 inches (190 mm). The eye bolts are on the outside of the bulkheads. The board is 156 mm long, which leaves roughly 30 mm of that clear length. The bay's inside length has not been measured, so 156 mm is the working length and not a measured fit. The Zephyr kit itself (04997) is motor ejection and has no avionics bay; its AC-98 coupler is the same 4 inch by 8 inch tube, and the dual-deploy conversion uses that e-bay.

The width is 76 mm. A 98 mm tube has room for a board up to about 88 mm (3.5 inches) once it is on a plywood sled, and 76 mm keeps a margin for the sled and the tube wall. LOC does not publish the center-to-center distance of the all-thread. The 4 inch bays run 1/4 inch rod the length of the bay. Measure the gap between the rods on the bay you actually have, and measure the inside length, before relying on this outline. The four M3 holes are what the sled has to match.

## Module outlines

Every plug-in module is drawn on the board at its real size, on the fabrication layer, the courtyard, and the silkscreen. No resistor, capacitor, diode, connector, or other part sits inside those outlines. The modules plug into female headers about 8.5 mm tall, so nothing tall is under them either. Low parts under a module are not used here. Everything is through-hole and hand-soldered.

The DevKit antenna keepout is the last 6.6 mm of the module, from x = 45.4 mm to 52.0 mm and y = 76.0 mm to 104.5 mm. That window has no copper pour, no tracks, and no other part. Espressif's module keepout is the reason. USB-C is at the left edge of the board, and a right-angle plug hangs off that edge. The RFM95W U.FL connector is at the right edge of the board, past the LoRa module.

| Module | Outline drawn | Source |
| --- | --- | --- |
| U1 ESP32 | 52.0 × 28.5 mm, USB end at the left edge | USB-C 30-pin DevKit listings are 52 × 28 mm and 52 × 28.5 mm. The original DOIT micro-USB board is 51.45 × 28.33 mm (espboards.dev). Buttons sit on the DevKit, inside this outline. The 52 mm side runs from the USB edge toward the middle of the board. |
| U2 LoRa | 29 × 25 mm | Adafruit RFM95W #3072, 29 × 25 × 4 mm. The 29 mm side is across the two headers. U.FL is outboard of the 5-pin row. |
| U3 microSD | 25.4 × 22.8 mm | Adafruit #4682. |
| U4 IMU | 21.2 × 16.4 mm | Common GY-521, excluding the pins. |
| U5 BME280 | 15.5 × 11.8 mm | Common 6-pin mini module. An Adafruit BME280 (about 17.8 × 19 mm) does not fit this header. |
| U6 GPS | 27.6 × 26.6 mm | GT-U7 PCB, about 26 × 26 mm. Listings give 27.6 × 26.6 mm, with positioning holes. The drawn hole is in the corner of that outline and is on the module, not drilled in this board. The U.FL mark is on the module face, and the short lead mark leaves the top edge into the gap before the LoRa module. The ceramic patch is a separate antenna on that lead. |
| U7 regulator | 17.1 × 12.0 mm | Pololu S7V8F3 #2122 courtyard, turned so the body is wide and short. |
| J8 compass | header only | The QMC5883P #6388 is not plugged onto this header. The silk rectangle is the header plastic. The module is wired off the board. |

## Silkscreen labels

Text is 1.0 mm high with a 0.15 mm stroke, which JLCPCB can print. Module names sit outside the outline so they stay visible after the module is installed. The ESP32 pin names are between the two sockets, under the DevKit; `U1 ESP32` to the right of the module stays visible. Polarity: electrolytic `+` is the square pad, the diode band is marked `K` toward the regulator, and the battery silk has `+` and `-`.

| Code | Part | Value | Orientation |
| --- | --- | --- | --- |
| U1 | ESP32 DevKit, sockets JEL and JER | 30-pin USB-C | Component side up. USB at the left edge, antenna pointing right, pin 1 at the antenna end. True top view: the top row, toward the battery, is EN to VIN (JER). The bottom row, toward the GPS, is GPIO23 to 3V3 (JEL). Rows 25.4 mm. |
| U2 | Adafruit RFM95W #3072 | 915 MHz LoRa | 9-pin header on the left, pin 1 toward the ESP32. U.FL at the right edge. |
| U3 | Adafruit microSD #4682 | | Card slot faces the left edge. Pin 1 (3V) is the end of the header toward the DevKit. |
| U4 | GY-521 MPU-6050 | | Pin 1 (+3.3 V) toward the battery. |
| U5 | 6-pin BME280 | | Pin 1 (+3.3 V) toward the battery. |
| U6 | GT-U7 | | Pin 1 (PPS) toward the battery, then TXD, RXD, GND, VCC. PPS goes to J11 pin 1. VCC comes only from J9 pin 2. Silk says `VCC FROM J9`. |
| U7 | Pololu S7V8F3 #2122 | 3.3 V | Pin row is SHDN, VIN, GND, VOUT from the USB side toward the antenna. Pin 1 is SHDN. Match the module. |
| J1 BAT | JST PH | | Pin 1 is +. The plug leaves the battery edge. |
| J_ARM | Arm header (J7) | | Pin 1, toward the battery, is battery positive. |
| D1 | 1N5817 | | Band toward the regulator. Silk `K` is the cathode. |
| D2 | LED | 3 mm | Flat side and the cathode go to ground. On when GPIO4 is high. |
| R1 | I2C pull-up | 4.7 k | SCL, GPIO22, to 3.3 V. |
| R2 | I2C pull-up | 4.7 k | SDA, GPIO21, to 3.3 V. |
| R3 | Divider, top | 100 k | Armed battery to GPIO35. |
| R4 | Divider, bottom | 100 k | GPIO35 to ground. |
| R5 | LED resistor | 470 ohm | |
| C1 | Electrolytic | 10 µF | Regulator input. `+` is the square pad. |
| C2 | Electrolytic | 10 µF | Regulator output. `+` is the square pad. |
| C3 | Electrolytic | 10 µF | 3.3 V, between the DevKit and the GPS module. |
| C4 | Electrolytic | 10 µF | 3.3 V, on the right side of the board. |
| C5 | Capacitor, optional | 100 nF | GPIO35 to ground. Not fitted. |
| J8 | QMC5883P #6388 | | Silk `MAG 6388`. Off-board. Pin 1 is VIN/3V3, then GND, SCL, SDA. Do not use 3Vo. |
| J9 | GPS power | | Pin 1 armed battery, pin 2 GPS VCC, pin 3 DevKit VIN. One jumper. 1-2 flight, 2-3 USB bench. |
| J10 | Spare I2C | | 3V3, GND, SDA, SCL. |
| J11 | PPS or DRDY | | Pin 1 GPS PPS, pin 2 GPIO39, pin 3 magnetometer DRDY. One jumper. |
| J12 | Test header | | 3V3, GND, VBAT after the arm header, DevKit VIN. |
| Q1 | 2N3904, optional | | Buzzer switch. Not fitted. Flat side as the silk shows. E, B, C with the flat toward you. |
| R6 | Base resistor, optional | 1 k | GPIO13 to the Q1 base. Not fitted. |
| BZ1 | Active buzzer, optional | 3 V | Pin 1 is 3.3 V. Not fitted. Fit only if the pin next to VIN is GPIO13. |
| T1 T2 T8 | DevKit zip ties | 3 mm | (16, 67), (34, 67), and (50, 67), on the battery side of the DevKit. |
| T3 T4 | GPS zip ties | 3 mm | (16, 148) and (30, 148). |
| T5 T6 | LoRa zip ties | 3 mm | (48, 148) and (62, 148). |
| T7 | Battery strain relief | 3 mm | (27, 13), beside J1. |
| T9 T10 | Extra zip ties | 3 mm | (72, 52) at the right edge, and (6, 16) at the battery-end left corner. |

## Fabrication

`gerbers/ATLaS-v1.1-JLCPCB.zip` is the set to upload: front and back copper, masks, silkscreens, the outline, plated and non-plated drills, and the job file. 2 layers, 76.0 × 156.0 mm, 1.6 mm, default FR-4. The drills are 233 plated holes and 14 non-plated holes: four 3.2 mm M3 mounting holes and ten 3.0 mm zip-tie holes. The back copper is a solid ground pour, with a hole over the DevKit antenna.

Pictures of this revision, with the module outlines drawn on the board, are in `docs/`:

- `docs/ATLaS-v1.1-top.png` and `docs/ATLaS-v1.1-bottom.png` are the 3D views.
- `docs/ATLaS-v1.1-top-2d.png` and `docs/ATLaS-v1.1-bottom-2d.png` are the flat plots. The top plot includes the fabrication and courtyard outlines.
- `docs/ATLaS-v1.1-dryfit.pdf` is a 1:1 drawing on US Letter, in the true top view. The battery end is at the top of the page and USB-C is on the left edge. Print it at actual size, 100 percent, not fit-to-page. The scale bar is 100 mm and the check square is 20 mm. The filled pad on each header is pin 1.

## Check these before you solder

These were checked against the vendor drawings and product pages, not against the physical parts in hand.

- ESP32 pin order is the common 30-pin clone. Read the silkscreen on your DORHEA board. If GND is not the pin next to VIN and the pin next to 3V3, the sockets do not match this board.
- Measure the distance between the two header rows. This board is 25.4 mm. A 0.9 inch (22.86 mm) DevKit will not fit, and there is no second set of holes for it.
- JST pin 1 is positive by the Adafruit and SparkFun convention. Beep the red wire to the + pad before you connect a battery.
- Pololu pin order SHDN, VIN, GND, VOUT is from the product text and the isometric drawing, not from a dimensioned pin-name figure. Match the labels on the bottom of the module. Backwards, the regulator is destroyed.
- This GT-U7 is the 5-pin board, PPS then TXD, RXD, GND, VCC, with pin 1 toward the battery. PPS goes to J11 pin 1 and is jumpered to GPIO39 only if you want the time pulse. VCC comes only from J9. Flight jumper is pins 1-2 (armed cell, before the diode, because this module needs 3.6–5 V). Bench jumper is pins 2-3. Confirm the header still reads in that order, and confirm NMEA with the flight jumper.
- Plug the DevKit in component side up, USB at the left edge, antenna pointing right. VIN must meet the left pin of the battery-side socket, and 3V3 must meet the left pin of the GPS-side socket. If 3V3 lands on VIN, the board and the module do not match.
- The microSD slot should face the left edge, not the IMU. Pin 1 of that header is the end toward the DevKit.
- The buzzer parts and C5 are optional and are not fitted. Before fitting the buzzer, confirm the DevKit pin next to VIN is GPIO13 and not ground.
- The S7V8F3 does not disconnect its output while it is enabled. USB and the armed battery will both drive 3.3 V. The rule is simply never to do both. USB alone does power the 3.3 V parts through the DevKit. It does not power the GPS unless J9 pins 2-3 are jumpered.
- The board is 76 mm wide and 156 mm long. 76 mm is for clearance in a 98 mm tube on a plywood sled, and the hard limit is 88 mm. Measure the bay's inside length and the all-thread gap before relying on either number.
