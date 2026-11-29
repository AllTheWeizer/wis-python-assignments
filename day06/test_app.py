import pytest

from day06.light_dose import calculate_light_dose
from day06.app import app


@pytest.fixture()
def client():
    app.config.update(TESTING=True)
    with app.test_client() as test_client:
        yield test_client


def test_home_page_displays_calculator(client):
    response = client.get("/")

    assert response.status_code == 200
    assert b"Optogenetics Light Dose Calculator" in response.data
    assert b'name="power_mw"' in response.data
    assert b'name="diameter_um"' in response.data
    assert b'name="duration_s"' in response.data


def test_valid_submission_displays_copied_calculation(client):
    response = client.post(
        "/",
        data={"power_mw": "1", "diameter_um": "200", "duration_s": "2"},
    )
    irradiance, dose = calculate_light_dose(1, 200, 2)

    assert response.status_code == 200
    assert f"{irradiance:.2f} mW/mm²".encode() in response.data
    assert f"{dose:.2f} mJ/mm²".encode() in response.data


@pytest.mark.parametrize(
    ("data", "expected_message"),
    [
        ({"power_mw": "not-a-number", "diameter_um": "200", "duration_s": "2"},
         b"Optical power (mW) must be a number."),
        ({"power_mw": "", "diameter_um": "200", "duration_s": "2"},
         b"Optical power (mW) is required."),
        ({"power_mw": "-1", "diameter_um": "200", "duration_s": "2"},
         b"Optical power cannot be negative."),
        ({"power_mw": "1", "diameter_um": "0", "duration_s": "2"},
         b"Fiber core diameter must be greater than zero."),
        ({"power_mw": "1", "diameter_um": "200", "duration_s": "-1"},
         b"Stimulation duration cannot be negative."),
        ({"power_mw": "NaN", "diameter_um": "200", "duration_s": "2"},
         b"Optical power (mW) must be a finite number."),
    ],
)
def test_invalid_submission_shows_error(client, data, expected_message):
    response = client.post("/", data=data)

    assert response.status_code == 400
    assert expected_message in response.data
    assert b"Results" not in response.data


def test_extreme_values_show_calculation_range_error(client):
    response = client.post(
        "/",
        data={"power_mw": "1", "diameter_um": "5e-324", "duration_s": "2"},
    )

    assert response.status_code == 400
    assert b"outside the supported calculation range" in response.data


def test_zero_power_is_valid(client):
    response = client.post(
        "/",
        data={"power_mw": "0", "diameter_um": "200", "duration_s": "2"},
    )

    assert response.status_code == 200
    assert b"0.00 mW/mm" in response.data
    assert b"0.00 mJ/mm" in response.data


def test_comparison_displays_equal_energy_example_with_units(client):
    response = client.post(
        "/",
        data={
            "action": "compare",
            "protocol_a_power_mw": "5",
            "protocol_a_pulse_width_ms": "10",
            "protocol_a_pulse_count": "5",
            "protocol_a_frequency_hz": "5",
            "protocol_b_power_mw": "2.5",
            "protocol_b_pulse_width_ms": "20",
            "protocol_b_pulse_count": "5",
            "protocol_b_frequency_hz": "5",
        },
    )

    assert response.status_code == 200
    assert b"5.00 mW" in response.data
    assert b"2.50 mW" in response.data
    assert b"10.00 ms" in response.data
    assert b"20.00 ms" in response.data
    assert b"50.00 ms" in response.data
    assert b"100.00 ms" in response.data
    assert b"250.00 \xc2\xb5J" in response.data
    assert b"5.00 Hz" in response.data
    assert b"50.0%" in response.data


def test_comparison_rejects_invalid_protocol_input(client):
    response = client.post(
        "/",
        data={
            "action": "compare",
            "protocol_a_power_mw": "5",
            "protocol_a_pulse_width_ms": "10",
            "protocol_a_pulse_count": "5",
            "protocol_a_frequency_hz": "0",
            "protocol_b_power_mw": "2.5",
            "protocol_b_pulse_width_ms": "20",
            "protocol_b_pulse_count": "5",
            "protocol_b_frequency_hz": "5",
        },
    )

    assert response.status_code == 400
    assert b"Frequency must be greater than zero." in response.data
    assert b"Protocol comparison" not in response.data
