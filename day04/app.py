"""Flask interface for the Day 3 optogenetics light-dose calculator."""
from __future__ import annotations
import math

from day04.light_dose import calculate_light_dose
from flask import Flask, render_template, request

app = Flask(__name__)

INPUTS = {
    "power_mw": "Optical power (mW)",
    "diameter_um": "Fiber core diameter (µm)",
    "duration_s": "Stimulation duration (s)",
}


def _parse_measurement(name: str, label: str, errors: dict[str, str]) -> float | None:
    raw_value = request.form.get(name, "").strip()
    if not raw_value:
        errors[name] = f"{label} is required."
        return None

    try:
        value = float(raw_value)
    except ValueError:
        errors[name] = f"{label} must be a number."
        return None

    if not math.isfinite(value):
        errors[name] = f"{label} must be a finite number."
        return None
    return value


@app.route("/", methods=["GET", "POST"])
def index():
    values = {name: request.form.get(name, "") for name in INPUTS}
    errors: dict[str, str] = {}
    result = None

    if request.method == "POST":
        measurements = {
            name: _parse_measurement(name, label, errors)
            for name, label in INPUTS.items()
        }

        if not errors:
            try:
                irradiance, dose = calculate_light_dose(
                    measurements["power_mw"],
                    measurements["diameter_um"],
                    measurements["duration_s"],
                )
            except ValueError as error:
                errors["form"] = str(error)
            except (OverflowError, ZeroDivisionError):
                errors["form"] = "These values are outside the supported calculation range."
            else:
                if math.isfinite(irradiance) and math.isfinite(dose):
                    result = {"irradiance": irradiance, "dose": dose}
                else:
                    errors["form"] = "These values are outside the supported calculation range."

    status_code = 400 if errors else 200
    return render_template(
        "index.html",
        errors=errors,
        inputs=INPUTS,
        result=result,
        values=values,
    ), status_code


if __name__ == "__main__":
    app.run(debug=False)
