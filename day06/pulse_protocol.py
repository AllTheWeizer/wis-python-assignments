"""Calculations for rectangular-pulse optical stimulation protocols."""

import math


def calculate_pulse_protocol(
    power_mw: float,
    pulse_width_ms: float,
    pulse_count: int,
    frequency_hz: float,
) -> dict[str, float | int]:
    """Return protocol details and total energy for rectangular light pulses."""
    measurements = (power_mw, pulse_width_ms, frequency_hz)
    if not all(math.isfinite(value) for value in measurements):
        raise ValueError("Protocol measurements must be finite numbers.")
    if power_mw < 0:
        raise ValueError("Optical power cannot be negative.")
    if pulse_width_ms <= 0:
        raise ValueError("Pulse width must be greater than zero.")
    if isinstance(pulse_count, bool) or not isinstance(pulse_count, int):
        raise ValueError("Pulse count must be a whole number.")
    if pulse_count <= 0:
        raise ValueError("Pulse count must be greater than zero.")
    if frequency_hz <= 0:
        raise ValueError("Frequency must be greater than zero.")

    total_on_time_ms = pulse_width_ms * pulse_count
    total_energy_uj = power_mw * total_on_time_ms
    if not math.isfinite(total_on_time_ms) or not math.isfinite(total_energy_uj):
        raise ValueError("These values are outside the supported calculation range.")

    return {
        "power_mw": power_mw,
        "pulse_width_ms": pulse_width_ms,
        "pulse_count": pulse_count,
        "frequency_hz": frequency_hz,
        "total_on_time_ms": total_on_time_ms,
        "total_energy_uj": total_energy_uj,
    }
