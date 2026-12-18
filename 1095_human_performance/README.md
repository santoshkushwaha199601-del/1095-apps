# 1095 — The Human Performance Journey

Android-first offline-capable web-app review build.

## Included
- Canonical 10-academy structure.
- Embedded 100-record lesson library: 10 lessons per academy, with authored instructional sections, key terms and recaps.
- Overview, daily-practice, journal and local progress foundation.
- Export/import progress backup.
- Service-worker offline cache foundation.
- Capacitor configuration as a starting point for Android packaging.

## Scope and safety
The 90 expanded lessons are instructional foundations, not individually peer-reviewed specialist coaching manuals. Boxing sparring, BJJ, takedowns, submissions and MMA partner practice require qualified in-person coaching. Do not practise dangerous partner techniques unsupervised. This is educational material, not medical advice or a substitute for a qualified coach. Stop if pain or unusual symptoms occur; seek professional assessment when appropriate.

## Preview
Open `index.html` in a modern browser. For PWA installation/offline behaviour, serve over HTTPS or localhost, then use the browser's Install app / Add to Home Screen option.

## Android packaging
This source bundle does not include a compiled APK or signing keys. A current Capacitor/Android toolchain, Android SDK, Gradle, signing configuration and real-device tests are required. Follow `../QA_TEST_PLAN.md`.
