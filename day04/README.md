# Day 04 — Optogenetics Light Dose Web Calculator

## What it does

This Flask application provides a browser form for calculating average
irradiance at the face of a circular fiber and light dose. It calls
`calculate_light_dose` from Day 3 directly, so the calculation is shared
rather than copied.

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

Open <http://127.0.0.1:5000/> in a browser. Enter the three measurements and
select **Calculate**. The result appears below the form. Stop the server with
Ctrl+C.

## Tests

Run both assignment test suites from the repository root:

```powershell
py -3 -m pytest day03\test_light_dose.py day04\test_app.py
```
