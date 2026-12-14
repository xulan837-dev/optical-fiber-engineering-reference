#!/usr/bin/env python3
"""
Optical, Infrared & Fiber-Optic Engineering Reference Formulas (MIT License)
Companion reference code for the 7 zero-login browser calculators at:
https://tuolango.com/engineering-tools/

Pure standard physics & ISO equations (zero external dependencies, Python 3.8+).
"""

from __future__ import annotations

import argparse
import json
import math
from typing import Dict, Sequence, Tuple


def thermal_lens_fov(
    res_h: int, res_v: int, pitch_um: float, focal_mm: float
) -> Dict[str, object]:
    """Calculate paraxial H/V/D FOV (deg) and IFOV (mrad) for LWIR/MWIR sensors.

    Web calculator: https://tuolango.com/infrared-lens-fov-ifov-calculator/
    """
    if res_h <= 0 or res_v <= 0 or pitch_um <= 0 or focal_mm <= 0:
        raise ValueError("Resolution, pixel pitch, and focal length must be > 0.")

    sensor_h_mm = res_h * pitch_um / 1000.0
    sensor_v_mm = res_v * pitch_um / 1000.0
    sensor_d_mm = math.hypot(sensor_h_mm, sensor_v_mm)

    hfov_deg = 2.0 * math.degrees(math.atan(sensor_h_mm / (2.0 * focal_mm)))
    vfov_deg = 2.0 * math.degrees(math.atan(sensor_v_mm / (2.0 * focal_mm)))
    dfov_deg = 2.0 * math.degrees(math.atan(sensor_d_mm / (2.0 * focal_mm)))
    ifov_mrad = pitch_um / focal_mm  # (pitch_um * 1e-3 mm / focal_mm) * 1000

    return {
        "sensor_mm": (round(sensor_h_mm, 3), round(sensor_v_mm, 3)),
        "hfov_deg": round(hfov_deg, 2),
        "vfov_deg": round(vfov_deg, 2),
        "dfov_deg": round(dfov_deg, 2),
        "ifov_mrad": round(ifov_mrad, 3),
    }


def window_min_thickness(
    unsupported_diameter_mm: float,
    pressure_diff_mpa: float,
    modulus_of_rupture_mpa: float,
    safety_factor: float = 4.0,
    clamped: bool = False,
) -> Dict[str, float]:
    """Calculate minimum circular optical window thickness under uniform pressure.

    Uses standard Roark flat circular plate stress relation:
        t = r * sqrt(K * SF * deltaP / M_R)
    where K = 1.24 (simply supported / unclamped) or K = 0.75 (clamped).

    Web calculator: https://tuolango.com/optical-window-material-fresnel-thickness-calculator/
    """
    if (
        unsupported_diameter_mm <= 0
        or pressure_diff_mpa <= 0
        or modulus_of_rupture_mpa <= 0
        or safety_factor <= 0
    ):
        raise ValueError("All mechanical inputs must be > 0.")

    k_factor = 0.75 if clamped else 1.24
    radius_mm = unsupported_diameter_mm / 2.0
    thickness_mm = radius_mm * math.sqrt(
        (k_factor * safety_factor * pressure_diff_mpa) / modulus_of_rupture_mpa
    )
    aspect_ratio = unsupported_diameter_mm / thickness_mm

    return {
        "k_factor": k_factor,
        "min_thickness_mm": round(thickness_mm, 3),
        "diameter_to_thickness_ratio": round(aspect_ratio, 2),
    }


def aspheric_sag(
    r_mm: float,
    radius_of_curvature_mm: float,
    conic_k: float = 0.0,
    even_coeffs: Sequence[float] = (),
) -> float:
    """Evaluate ISO 10110-12 even-asphere surface sag z(r) in mm.

    even_coeffs maps to (A4, A6, A8, A10, ...) for r^4, r^6, r^8, ...
    Guide: https://tuolango.com/aspheric-vs-spherical-lens-molding-cnc-spdt-rfq-guide/
    """
    if radius_of_curvature_mm == 0:
        raise ValueError("Radius of curvature cannot be 0.")

    c = 1.0 / radius_of_curvature_mm
    radicand = 1.0 - (1.0 + conic_k) * (c * c) * (r_mm * r_mm)
    if radicand < 0:
        raise ValueError("Radial coordinate r exceeds valid conic domain.")

    base_sag = (c * r_mm * r_mm) / (1.0 + math.sqrt(radicand))
    poly_sag = sum(
        coeff * (r_mm ** (4 + 2 * idx)) for idx, coeff in enumerate(even_coeffs)
    )
    return base_sag + poly_sag


def iso10110_flatness_convert(
    fringes: float, test_wavelength_nm: float = 632.8
) -> Dict[str, float]:
    """Convert ISO 10110 optical fringes (at test wavelength) to PV nm & lambda/N.

    1 fringe corresponds to lambda / 2 surface departure.
    Web converter: https://tuolango.com/iso-10110-tolerance-scratch-dig-converter/
    """
    if fringes <= 0 or test_wavelength_nm <= 0:
        raise ValueError("Fringes and test wavelength must be > 0.")

    waves_pv = fringes / 2.0
    pv_nm = waves_pv * test_wavelength_nm
    lambda_denominator = 1.0 / waves_pv

    return {
        "fringes": round(fringes, 4),
        "waves_pv": round(waves_pv, 4),
        "lambda_over_n": round(lambda_denominator, 2),
        "pv_nm": round(pv_nm, 2),
    }


def thick_lens_efl_bfl(
    index_n: float, r1_mm: float, r2_mm: float, center_thickness_mm: float
) -> Dict[str, float]:
    """Calculate thick-lens EFL and BFL via the Gullstrand/Lensmaker equation.

    Sign convention: standard Cartesian (convex toward incoming light has R1 > 0).
    Use float('inf') for a plano surface.
    Web calculator: https://tuolango.com/optical-lens-focal-length-spot-size-calculator/
    """
    if index_n <= 1.0 or center_thickness_mm < 0:
        raise ValueError("Refractive index must be > 1.0 and thickness >= 0.")

    c1 = 0.0 if math.isinf(r1_mm) else 1.0 / r1_mm
    c2 = 0.0 if math.isinf(r2_mm) else 1.0 / r2_mm

    power = (index_n - 1.0) * (
        c1 - c2 + ((index_n - 1.0) * center_thickness_mm * c1 * c2) / index_n
    )
    if abs(power) < 1e-12:
        raise ValueError("Zero optical power configuration.")

    efl = 1.0 / power
    bfl = efl * (1.0 - ((index_n - 1.0) * center_thickness_mm * c1) / index_n)
    return {"efl_mm": round(efl, 3), "bfl_mm": round(bfl, 3)}


def gaussian_spot_diameter_um(
    wavelength_nm: float,
    focal_mm: float,
    input_beam_d_mm: float,
    m2: float = 1.0,
) -> Dict[str, float]:
    """Calculate diffraction-limited focused Gaussian spot diameter (2*w0) & Rayleigh range."""
    if wavelength_nm <= 0 or focal_mm <= 0 or input_beam_d_mm <= 0 or m2 < 1.0:
        raise ValueError("Optical parameters must be positive and M^2 >= 1.0.")

    wavelength_mm = wavelength_nm * 1e-6
    spot_mm = (4.0 * m2 * wavelength_mm * focal_mm) / (math.pi * input_beam_d_mm)
    w0_mm = spot_mm / 2.0
    rayleigh_mm = (math.pi * w0_mm * w0_mm) / (m2 * wavelength_mm)
    return {
        "spot_diameter_um": round(spot_mm * 1000.0, 2),
        "rayleigh_range_mm": round(rayleigh_mm, 4),
        "depth_of_focus_mm": round(2.0 * rayleigh_mm, 4),
    }


def fiber_link_loss_budget(
    length_km: float,
    attenuation_db_km: float = 0.35,
    connector_pairs: int = 2,
    splices: int = 0,
    connector_loss_db: float = 0.3,
    splice_loss_db: float = 0.1,
    safety_margin_db: float = 3.0,
) -> Dict[str, float]:
    """Calculate total passive fiber link loss & required optical power budget (dB).

    Web calculator: https://tuolango.com/fiber-optic-link-loss-budget-calculator/
    """
    if length_km < 0 or attenuation_db_km < 0 or connector_pairs < 0 or splices < 0:
        raise ValueError("Link length, attenuation, and counts must be >= 0.")

    fiber_db = length_km * attenuation_db_km
    conn_db = connector_pairs * connector_loss_db
    splice_db = splices * splice_loss_db
    passive_total_db = fiber_db + conn_db + splice_db
    design_budget_db = passive_total_db + safety_margin_db

    return {
        "fiber_loss_db": round(fiber_db, 3),
        "connector_loss_db": round(conn_db, 3),
        "splice_loss_db": round(splice_db, 3),
        "passive_total_db": round(passive_total_db, 3),
        "design_budget_with_margin_db": round(design_budget_db, 3),
    }


def laser_fluence_lidt(
    beam_diameter_mm: float,
    pulse_energy_mj: float = 0.0,
    pulse_duration_ns: float = 10.0,
    rep_rate_hz: float = 20.0,
    cw_power_w: float = 0.0,
    ref_lidt: float = 10.0,
    ref_pulse_ns: float = 10.0,
) -> Dict[str, float]:
    """Calculate pulsed Gaussian peak fluence (2E/A), peak power density (GW/cm2),
    ISO 21254 nanosecond tau^0.5 LIDT scaling, or CW linear power density (P/d in kW/cm).

    Web calculator: https://tuolango.com/laser-fluence-lidt-scaling-calculator/
    """
    if beam_diameter_mm <= 0 or ref_lidt <= 0:
        raise ValueError("Beam diameter and reference LIDT must be > 0.")

    d_cm = beam_diameter_mm / 10.0
    area_cm2 = math.pi * (d_cm / 2.0) ** 2

    if cw_power_w > 0:
        p_kw = cw_power_w / 1000.0
        avg_irrad = p_kw / area_cm2
        peak_irrad = 2.0 * avg_irrad
        linear_kw_cm = p_kw / d_cm
        return {
            "beam_area_cm2": round(area_cm2, 4),
            "cw_linear_density_kw_cm": round(linear_kw_cm, 3),
            "cw_avg_irradiance_kw_cm2": round(avg_irrad, 3),
            "cw_peak_irradiance_kw_cm2": round(peak_irrad, 3),
            "safety_margin": round(ref_lidt / linear_kw_cm, 2),
        }

    if pulse_energy_mj <= 0 or pulse_duration_ns <= 0 or ref_pulse_ns <= 0:
        raise ValueError("Pulsed energy and pulse durations must be > 0.")

    e_j = pulse_energy_mj / 1000.0
    f_avg = e_j / area_cm2
    f_peak = 2.0 * f_avg
    i_peak_gw = (f_peak / (pulse_duration_ns * 1e-9)) / 1e9
    scaled_lidt = ref_lidt * math.sqrt(pulse_duration_ns / ref_pulse_ns)
    return {
        "beam_area_cm2": round(area_cm2, 4),
        "avg_fluence_j_cm2": round(f_avg, 4),
        "peak_fluence_j_cm2": round(f_peak, 4),
        "peak_power_density_gw_cm2": round(i_peak_gw, 4),
        "avg_power_w": round(e_j * rep_rate_hz, 3),
        "scaled_lidt_j_cm2": round(scaled_lidt, 3),
        "safety_margin": round(scaled_lidt / f_peak, 2),
    }


def run_self_tests() -> None:
    """Verify all equations against known analytical values."""
    fov = thermal_lens_fov(1280, 1024, 12.0, 25.0)
    assert abs(fov["ifov_mrad"] - 0.48) < 1e-3, fov
    assert 33.0 < fov["hfov_deg"] < 35.0, fov

    win = window_min_thickness(50.0, 1.0, 50.0, safety_factor=4.0, clamped=False)
    assert abs(win["min_thickness_mm"] - 7.874) < 0.01, win

    sag_sphere = aspheric_sag(10.0, 50.0, conic_k=0.0)
    expected_sphere = 50.0 - math.sqrt(50.0**2 - 10.0**2)
    assert abs(sag_sphere - expected_sphere) < 1e-9

    iso = iso10110_flatness_convert(0.5, 632.8)
    assert abs(iso["lambda_over_n"] - 4.0) < 1e-6
    assert abs(iso["pv_nm"] - 158.2) < 0.1

    lens = thick_lens_efl_bfl(1.5, 50.0, float("inf"), 5.0)
    assert abs(lens["efl_mm"] - 100.0) < 1e-3
    assert abs(lens["bfl_mm"] - 96.667) < 0.01

    spot = gaussian_spot_diameter_um(1064.0, 100.0, 5.0, m2=1.0)
    assert abs(spot["spot_diameter_um"] - 27.09) < 0.1, spot

    link = fiber_link_loss_budget(10.0, 0.35, connector_pairs=4, splices=2, safety_margin_db=3.0)
    assert abs(link["passive_total_db"] - 4.9) < 1e-6
    assert abs(link["design_budget_with_margin_db"] - 7.9) < 1e-6

    lidt_p = laser_fluence_lidt(5.0, pulse_energy_mj=50.0, pulse_duration_ns=10.0, rep_rate_hz=20.0, ref_lidt=10.0, ref_pulse_ns=10.0)
    assert abs(lidt_p["peak_fluence_j_cm2"] - 0.5093) < 0.001, lidt_p
    lidt_c = laser_fluence_lidt(5.0, cw_power_w=500.0, ref_lidt=5.0)
    assert abs(lidt_c["cw_linear_density_kw_cm"] - 1.0) < 1e-6, lidt_c


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Optical, Infrared & Fiber Engineering Reference CLI"
    )
    parser.add_argument("--self-test", action="store_true", help="Run analytical self-tests")
    parser.add_argument("--demo", action="store_true", help="Print sample calculations as JSON")
    args = parser.parse_args()

    if args.self_test:
        run_self_tests()
        print("ALL 8 ANALYTICAL SELF-TESTS PASSED")
        return

    sample = {
        "lwir_1280x1024_25mm": thermal_lens_fov(1280, 1024, 12.0, 25.0),
        "window_50mm_1MPa_fused_silica": window_min_thickness(50.0, 1.0, 50.0, 4.0),
        "asphere_sag_r10_R50_mm": round(aspheric_sag(10.0, 50.0, conic_k=-0.5), 6),
        "iso10110_half_fringe_632_8nm": iso10110_flatness_convert(0.5, 632.8),
        "plano_convex_n1_5_R50": thick_lens_efl_bfl(1.5, 50.0, float("inf"), 5.0),
        "laser_1064nm_f100_D5": gaussian_spot_diameter_um(1064.0, 100.0, 5.0),
        "os2_10km_1310nm_budget": fiber_link_loss_budget(10.0, 0.35, 4, 2, 0.3, 0.1, 3.0),
    }
    print(json.dumps(sample, indent=2))


if __name__ == "__main__":
    main()
