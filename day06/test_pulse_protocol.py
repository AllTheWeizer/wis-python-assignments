import pytest

from day06.pulse_protocol import calculate_pulse_protocol


def test_equal_energy_protocols_can_be_compared():
    protocol_a = calculate_pulse_protocol(5, 10, 5, 5)
    protocol_b = calculate_pulse_protocol(2.5, 20, 5, 5)

    assert protocol_a["power_mw"] == 5
    assert protocol_a["total_on_time_ms"] == 50
    assert protocol_a["total_energy_uj"] == 250
    assert protocol_b["power_mw"] == 2.5
    assert protocol_b["total_on_time_ms"] == 100
    assert protocol_b["total_energy_uj"] == 250


def test_unequal_energy_protocols_have_distinct_total_energy():
    protocol_a = calculate_pulse_protocol(5, 10, 5, 5)
    protocol_b = calculate_pulse_protocol(2.5, 20, 4, 5)

    assert protocol_a["total_energy_uj"] == 250
    assert protocol_b["total_energy_uj"] == 200


@pytest.mark.parametrize(
    ("power_mw", "pulse_width_ms", "pulse_count", "frequency_hz", "message"),
    [
        (-1, 10, 5, 5, "Optical power cannot be negative."),
        (5, 0, 5, 5, "Pulse width must be greater than zero."),
        (5, 10, 0, 5, "Pulse count must be greater than zero."),
        (5, 10, 5.5, 5, "Pulse count must be a whole number."),
        (5, 10, 5, 0, "Frequency must be greater than zero."),
    ],
)
def test_invalid_protocol_inputs_are_rejected(
    power_mw, pulse_width_ms, pulse_count, frequency_hz, message
):
    with pytest.raises(ValueError, match=message):
        calculate_pulse_protocol(power_mw, pulse_width_ms, pulse_count, frequency_hz)
