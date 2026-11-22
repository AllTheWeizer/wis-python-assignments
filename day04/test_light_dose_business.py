import pytest

from day04.light_dose import calculate_light_dose


def test_calculates_known_irradiance_and_light_dose():
    irradiance, dose = calculate_light_dose(1, 200, 2)

    assert irradiance == pytest.approx(31.830988618379067)
    assert dose == pytest.approx(63.66197723675813)


def test_zero_power_gives_zero_irradiance_and_dose():
    assert calculate_light_dose(0, 200, 5) == (0, 0)


def test_zero_duration_gives_zero_dose():
    irradiance, dose = calculate_light_dose(1, 200, 0)

    assert irradiance == pytest.approx(31.830988618379067)
    assert dose == 0


@pytest.mark.parametrize(
    ("power_mw", "diameter_um", "duration_s", "message"),
    [
        (-1, 200, 1, "Optical power cannot be negative."),
        (1, 0, 1, "Fiber core diameter must be greater than zero."),
        (1, -200, 1, "Fiber core diameter must be greater than zero."),
        (1, 200, -1, "Stimulation duration cannot be negative."),
    ],
)
def test_rejects_invalid_measurements(power_mw, diameter_um, duration_s, message):
    with pytest.raises(ValueError, match=message):
        calculate_light_dose(power_mw, diameter_um, duration_s)


def test_irradiance_scales_linearly_with_optical_power():
    irradiance, dose = calculate_light_dose(3, 200, 2)

    assert irradiance == pytest.approx(95.4929658551372)
    assert dose == pytest.approx(190.9859317102744)


def test_irradiance_has_inverse_square_dependence_on_fiber_diameter():
    irradiance, dose = calculate_light_dose(1, 400, 2)

    assert irradiance == pytest.approx(7.957747154594767)
    assert dose == pytest.approx(15.915494309189533)


def test_light_dose_scales_linearly_with_duration():
    irradiance, dose = calculate_light_dose(1, 200, 4)

    assert irradiance == pytest.approx(31.830988618379067)
    assert dose == pytest.approx(127.32395447351627)
