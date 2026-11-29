"""Flask interface for the optogenetics light-dose and pulse calculators."""

import math

from flask import Flask, render_template, request

from day06.light_dose import calculate_light_dose
from day06.pulse_protocol import calculate_pulse_protocol

app = Flask(__name__)

INPUTS = {
    "power_mw": "Optical power (mW)",
    "diameter_um": "Fiber core diameter (µm)",
    "duration_s": "Stimulation duration (s)",
}

PROTOCOL_INPUTS = (
    ("power_mw", "Peak optical power (mW)", "any"),
    ("pulse_width_ms", "Pulse width (ms)", "any"),
    ("pulse_count", "Pulse count", "1"),
    ("frequency_hz", "Frequency (Hz)", "any"),
)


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


def _parse_pulse_count(name: str, errors: dict[str, str]) -> int | None:
    raw_value = request.form.get(name, "").strip()
    if not raw_value:
        errors[name] = "Pulse count is required."
        return None

    try:
        value = int(raw_value)
    except ValueError:
        errors[name] = "Pulse count must be a whole number."
        return None
    return value


def _parse_protocol(prefix: str, errors: dict[str, str]) -> dict | None:
    power_name = f"{prefix}_power_mw"
    width_name = f"{prefix}_pulse_width_ms"
    count_name = f"{prefix}_pulse_count"
    frequency_name = f"{prefix}_frequency_hz"
    measurements = {
        "power_mw": _parse_measurement(
            power_name, f"{prefix.upper()} peak optical power (mW)", errors
        ),
        "pulse_width_ms": _parse_measurement(
            width_name, f"{prefix.upper()} pulse width (ms)", errors
        ),
        "pulse_count": _parse_pulse_count(count_name, errors),
        "frequency_hz": _parse_measurement(
            frequency_name, f"{prefix.upper()} frequency (Hz)", errors
        ),
    }

    if errors:
        return None

    try:
        return calculate_pulse_protocol(**measurements)
    except ValueError as error:
        errors[f"{prefix}_form"] = f"{prefix.upper()}: {error}"
    return None


@app.route("/", methods=["GET", "POST"])
def index():
    protocol_names = (
        f"protocol_{protocol}_{field}"
        for protocol in ("a", "b")
        for field, _, _ in PROTOCOL_INPUTS
    )
    values = {
        name: request.form.get(name, "")
        for name in (*INPUTS, *protocol_names)
    }
    errors: dict[str, str] = {}
    result = None
    comparison = None

    if request.method == "POST":
        if request.form.get("action") == "compare":
            protocol_a = _parse_protocol("protocol_a", errors)
            protocol_b = _parse_protocol("protocol_b", errors)
            if not errors:
                comparison = {"protocol_a": protocol_a, "protocol_b": protocol_b}
        else:
            measurements = {
                name: _parse_measurement(name, label, errors)
                for name, label in INPUTS.items()
            }

        if not errors and comparison is None:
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
        protocol_inputs=PROTOCOL_INPUTS,
        result=result,
        comparison=comparison,
        values=values,
    ), status_code


if __name__ == "__main__":
    app.run(debug=False)
