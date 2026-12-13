# Veranda sensor

Temperature, humidity and motion sensor for the veranda, connected to Home Assistant. It runs
[ESPHome](https://esphome.io/).

![Wiring diagram](docs/wiring.png)

Vector file: [`docs/wiring.svg`](docs/wiring.svg). The layout follows the style of the assembly
diagrams by [Survival Hacking](https://github.com/SurvivalHacking).

## Parts

| Qty | Part |
|---|---|
| 1 | NodeMCU (ESP8266) |
| 1 | DHT22 / AM2302 module |
| 1 | HC-SR501 PIR motion sensor |
| 1 | isolated AC-DC module, 85-265 V AC to 5 V 700 mA |
| 1 | T500 mA fuse on the live wire (suggested, **not fitted** on the original) |

## Wiring

| NodeMCU | Goes to |
|---|---|
| D2 | DHT22 data |
| 3V3 | DHT22 VCC |
| D4 | HC-SR501 OUT |
| VIN | supply +5 V, HC-SR501 VCC |
| GND | DHT22, HC-SR501 and supply GND |

A bare DHT22 (without the small board) needs a 10 k resistor between data and VCC.

**D4 is a boot pin (GPIO2).** A sensor holding it low at power-up can keep the board from starting.
If yours does not boot, move the sensor to another free pin and change `pin:` in the configuration.

## Mains voltage

The supply module is connected to 230 V. Unplug before touching it, use a closed insulating box,
keep the mains wires away from the low-voltage side, and have it done by someone qualified.

## Firmware

[`esphome/temp_veranda.yaml`](esphome/temp_veranda.yaml):

1. Copy `secrets.yaml.example` to `secrets.yaml` and fill it in.
2. Install with ESPHome.

The API is encrypted; the web page, the updates over WiFi and the fallback hotspot ask for a
password. The web page has a dark theme (`dark.js`).

## License

Diagram and documentation: [CERN-OHL-P-2.0](LICENSE). Code: [MIT](esphome/LICENSE).

More devices: [esphome-projects](https://github.com/Boogs77/esphome-projects).
