# Day 06 — Optogenetics Stimulation Calculator

## What the calculator does

This Flask application calculates average irradiance at the face of a circular
fiber and light dose from optical power, fiber-core diameter, and stimulation
duration. It also compares two rectangular-pulse stimulation protocols by
peak optical power, pulse width, pulse count, frequency, total light-on time,
and total optical energy.

The fiber-tip calculation reports irradiance in mW/mm² and dose in mJ/mm².
The pulse comparison reports power in mW, width and total light-on time in ms,
frequency in Hz, and energy in µJ. Pulse energy is calculated as peak power
multiplied by the sum of pulse widths. It is an optical-energy comparison,
not a model of tissue light delivery or neural activation.

## Day 06 changes

Day 06 starts with copies of the working Day 05 application, tests, example
CSV, and template from `day04/`. The original `day04/` assignment is unchanged.
The original light-dose calculator remains available. A second form now
compares two rectangular-pulse protocols, validates their inputs, and displays
all values and units side by side. Frequency is shown as a protocol parameter;
total light-on time and energy are calculated from pulse width and count.

### Example comparison

Enter these values in the protocol comparison form:

| Input | Protocol A | Protocol B |
|---|---:|---:|
| Peak optical power | 5 mW | 2.5 mW |
| Pulse width | 10 ms | 20 ms |
| Pulse count | 5 | 5 |
| Frequency | 5 Hz | 5 Hz |

Expected output:

| Measurement | Protocol A | Protocol B |
|---|---:|---:|
| Peak optical power | 5.00 mW | 2.50 mW |
| Pulse width | 10.00 ms | 20.00 ms |
| Pulse count | 5 | 5 |
| Frequency | 5.00 Hz | 5.00 Hz |
| Total light-on time | 50.00 ms | 100.00 ms |
| Total optical energy | 250.00 µJ | 250.00 µJ |

Protocol B uses half the peak power and twice the total light-on time. Equal
total optical energy does not imply equal neural activation.

## Install

From a fresh clone, run these commands from the repository root in PowerShell:

```powershell
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r day06\requirements.txt
```

The dependencies are Flask for the web application and pytest for the tests.

## Run the application

From the repository root:

```powershell
py -3 -m day06.app
```

Open <http://127.0.0.1:5000/> in a browser. Use either the fiber-tip
light-dose form or the protocol comparison form. Stop the development server
with Ctrl+C.

The copied command-line light-dose example can also be run from the root:

```powershell
py -3 day06\light_dose.py
```

## Run the tests

From the repository root:

```powershell
py -3 -m pytest day06\test_app.py day06\test_light_dose_business.py day06\test_pulse_protocol.py
```

The Day 5 tests continue to cover the existing calculator. The added protocol
tests cover equal- and unequal-energy examples, invalid inputs, and the
side-by-side web output.

## Interaction with AI

I asked an AI coding assistant to copy the Day 5 application and tests into a
new `day06/` folder, add a side-by-side rectangular-pulse protocol comparison,
write the setup and usage instructions, and test the requested example. The
assistant copied the application and existing tests, implemented the
comparison and focused tests, and drafted this README. I checked the copied
tests, ran the new tests, submitted the documented values through the Flask
application, and confirmed the expected output and units.
