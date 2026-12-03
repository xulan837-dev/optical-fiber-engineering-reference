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
