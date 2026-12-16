# Day 04 — Optogenetics Light Dose Web Calculator

## What it does

This Flask application provides a browser form for calculating average
irradiance at the face of a circular fiber and light dose. Day 4 contains
preserved copies of Day 3's `light_dose.py` computational implementation and
`experiments.csv` data. The Flask app imports and uses
`calculate_light_dose` from its local `day04.light_dose` module. Day 3 remains
unchanged.

Enter optical power in mW, fiber core diameter in µm, and stimulation duration
in seconds. The results are shown in mW/mm² and mJ/mm². Empty, non-numeric,
non-finite, and physically invalid values are rejected with an error message.
Extremely small or large inputs that cannot produce finite results are also
reported as calculation-range errors.

The calculation represents average values at the fiber face; it does not model
light scattering or absorption in tissue or account for a nonuniform beam.

## Install

From the repository root, create and activate a virtual environment if desired,
then install the Day 4 dependencies:

```powershell
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
py -3 -m pip install -r day04\requirements.txt
```

## Launch and use

From the repository root, start the development server:

```powershell
py -3 -m day04.app
```

### macOS/Linux
```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r day04/requirements.txt
python -m day04.app
```

Open <http://127.0.0.1:5000/> in a browser. Enter the three measurements and
select **Calculate**. The result appears below the form. Stop the server with
Ctrl+C.

To run the preserved Day 4 command-line version and load its local CSV:

```powershell
py -3 day04\light_dose.py
```

## Day 5 business-logic tests

`test_light_dose_business.py` tests `calculate_light_dose` directly, separately
from the Flask interface tests. It checks known irradiance and light-dose
results, zero power and duration, rejection of negative power or duration and
zero or negative fiber diameter, and the expected scaling with optical power,
fiber diameter, and duration.

Run all Day 3 and Day 4 tests from the repository root:

```powershell
py -3 -m pytest day03\test_light_dose.py day04\test_app.py day04\test_light_dose_business.py
```
