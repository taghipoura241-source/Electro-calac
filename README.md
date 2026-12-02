# ElectroCalc Android project

This is an initial Android project for an electrical calculator.

## Features
- English interface
- Dark background with yellow accent
- DC calculations: P, V, I and R using Ohm's law and power equations
- Single-phase AC calculations: real power P, RMS voltage V, RMS current I and power factor PF
- Formula shown with each result

## Important scope notes
- AC mode is single-phase and uses RMS values.
- AC real power is calculated with `P = V x I x PF`.
- AC mode does not treat `V/I` as resistance. For general AC loads, that ratio is impedance magnitude, not necessarily resistance.
- This is an initial educational version. It has not yet been built or tested on a physical Android device. Verify calculations and UI before public release.
- This is not a substitute for electrical safety procedures or professional measurements.

## Build
The included GitHub Actions workflow can be run manually after uploading this project to a GitHub repository:
1. Open the repository's Actions tab.
2. Select `Build ElectroCalc APK`.
3. Choose `Run workflow`.
4. When it finishes, download the `ElectroCalc-debug-apk` artifact.

A debug APK is for testing. Public store publication normally requires a properly signed release build and the store's current developer requirements.
