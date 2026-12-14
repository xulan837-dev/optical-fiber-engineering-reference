# Optical, Infrared & Fiber Engineering Formulas & Free Calculators

A practical, open-source engineering cheat sheet of pure-geometry optical, infrared thermal imaging, precision metrology (ISO 10110 / MIL-PRF-13830B) and fiber-optic link budget formulas, paired with 7 free no-login interactive calculators (EN / ZH / RU).

> **Interactive Web Suite (All 7 Free Tools):** https://tuolango.com/engineering-tools/

---

## 1. Infrared & Thermal Lens Geometry (MWIR 3–5 μm / LWIR 8–12 μm)

- **Horizontal Field of View (HFOV):** `HFOV = 2 * atan(W / (2 * f))`
- **Instantaneous Field of View (IFOV, mrad):** `IFOV = (p / f) * 1000` (where `p` is pixel pitch in μm and `f` is focal length in mm)
- **Ground Sample Distance per pixel (GSD):** `GSD = R * IFOV` (pure geometry — actual DRI depends on NETD, ΔT, MTF and atmosphere)
- **Live Interactive Calculator (52 MWIR/LWIR catalog lenses):** https://tuolango.com/infrared-lens-fov-ifov-calculator/

## 2. Optical Window Fresnel Loss & Roark Pressure Thickness (UV–LWIR)

- **Normal-Incidence Single-Surface Fresnel Reflectance:** `R = ((n - 1) / (n + 1))^2`
- **Uncoated Two-Surface Transmission (neglecting bulk absorption):** `T = (1 - R) / (1 + R)`
- **Circular Pressure Window Min Thickness (Roark):** `t = r * sqrt((K * dP * SF) / sigma_R)` (`K = 1.125` unclamped, `K = 0.75` clamped)
- **Live Interactive Calculator (Fused Silica, N-BK7, Sapphire, CaF2, BaF2, Si, Ge, ZnSe):** https://tuolango.com/optical-window-material-fresnel-thickness-calculator/

## 3. ISO 10110-5 Flatness (Fringes / λ/X / nm) & MIL-PRF-13830B Scratch-Dig

- **1 Interferometer Fringe (PV):** `λ / 2` (`316.4 nm` at 632.8 nm HeNe; `273.0 nm` at 546.07 nm e-line; `5,300 nm` at 10.6 μm CO2)
- **Live Interactive Converter:** https://tuolango.com/iso-10110-tolerance-scratch-dig-converter/

## 4. Gaussian Laser Spot Size & Cylindrical Laser Line Fan Angle

- **Focused Gaussian Spot Diameter (`2w0`):** `2w0 = (4 * M^2 * lambda * f) / (pi * D)`
- **Cylindrical Laser Line Half-Fan Angle:** `theta/2 = atan(D / (2 * |f|))`
- **Live Interactive Calculator:** https://tuolango.com/optical-lens-focal-length-spot-size-calculator/

## 5. Fiber Optic Link Loss Budget & 10G–1.6T Transceivers

- **Total Optical Link Loss:** `L_total = (alpha * d) + (N_conn * L_conn) + (N_splice * L_splice) + Margin`
- **Fiber Link Loss Calculator (OS2 / OM3 / OM4, 10G–800G):** https://tuolango.com/fiber-optic-link-loss-budget-calculator/
- **10G–100G Transceiver, AOC & DAC Link Selector:** https://tuolango.com/optical-transceiver-link-selector/
- **Structured Optics & Fiber RFQ Spec Builder:** https://tuolango.com/custom-optics-fiber-rfq-spec-builder/

## Technical Reference Guides

- [1280×1024 / 12 μm LWIR Thermal Lens Selection Guide](https://tuolango.com/lwir-lens-selection-1280x1024-12um-detector-guide/)
- [800G & 1.6T OSFP vs. QSFP-DD Optical Transceiver Guide](https://tuolango.com/800g-1-6t-optical-transceiver-osfp-qsfp-dd-buyer-guide/)
- [ISO 10110 Optical Drawing Specification Guide](https://tuolango.com/iso-10110-optical-drawing-specification-guide-custom-optics/)
- [Custom Optical Window & Lens Cost Factors Guide](https://tuolango.com/custom-optical-window-lens-cost-factors-pricing-rfq-guide/)
- [MPO/MTP & LC Polarity (Type A/B/C) & APC/UPC Guide](https://tuolango.com/fiber-optic-patch-cord-mpo-mtp-lc-polarity-upc-apc-guide/)

## License

MIT License — engineering reference maintained by [TUOLAN TRADE](https://tuolango.com/).

---

## Runnable Python Reference (`optical_formulas.py`)

This repository now includes a zero-dependency Python 3.8+ script (`optical_formulas.py`) implementing the core paraxial thermal FOV/IFOV, Roark optical window stress, ISO 10110-12 even-asphere sag, ISO 10110 flatness conversion, thick-lens EFL/BFL, Gaussian laser spot, and fiber-optic link budget formulas:

```bash
# Run all 7 analytical self-tests
python optical_formulas.py --self-test

# Print sample calculations as JSON
python optical_formulas.py --demo
```

## Additional Technical Engineering Guides & Articles

- [CNC-Polished Aspheric Lenses vs. PGM & SPDT (Catalog & Engineering Spec)](https://tuolango.com/optical-lenses/aspherical-lenses/)
- [Custom Optical Window & Lens 7 Engineering Cost Factors](https://tuolango.com/custom-optical-window-lens-cost-factors-pricing-rfq-guide/)
- [Custom Optical Objective Lens Assemblies: OEM 3D STEP & Zemax NDA Checklist](https://tuolango.com/custom-optical-objective-lens-assembly-oem-design-rfq-guide/)
- [UAV Gimbal Thermal Imaging Optics Solution Overview](https://tuolango.com/solutions/uav-gimbal-thermal-imaging-optics/)
- [DEV Community: CNC-Polished Aspheric Lenses vs. PGM & SPDT Engineering Guide](https://dev.to/xulan837dev/cnc-polished-aspheric-lenses-vs-pgm-spdt-optical-tolerance-cost-engineering-guide-7-free-29l5)
- [DEV Community: LWIR & MWIR Thermal Lens Integration & Python FOV/IFOV Math](https://dev.to/xulan837dev/lwir-mwir-thermal-imaging-lens-integration-python-fovifov-math-ip67-sealing-zemax-nda-2c6)
### December 2026 Updates (v1.1)

- Added `laser_fluence_lidt()` to `optical_formulas.py` (8/8 analytical self-tests passing): pulsed TEM00 peak fluence (`2E/A`), peak power density (`GW/cm²`), ISO 21254 nanosecond `τ^0.5` scaling, and CW linear power density (`P/d`).
- [Tool #8: Laser Fluence & ISO 21254 LIDT Scaling Calculator](https://tuolango.com/laser-fluence-lidt-scaling-calculator/)
- [Expanded 76-Model MWIR & LWIR Infrared Lens Catalog (with 2D Outline Drawings)](https://tuolango.com/optical-lenses/infrared-lenses/) — including the motorized [25/125 mm Dual-FOV LWIR Lens (KI602521)](https://tuolango.com/optical-lenses/infrared-lenses/25-125-mm-dual-fov-lwir-lens-ki602521/)
- [DEV Community: Laser Fluence, Peak Power Density & ISO 21254 LIDT Scaling in Python](https://dev.to/xulan837dev/laser-fluence-peak-power-density-iso-21254-lidt-scaling-in-python-free-web-calculator-3ib1)
