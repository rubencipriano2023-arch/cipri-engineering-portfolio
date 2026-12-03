# CIPRI MOBILE

A native Android demonstration app that presents the CIPRI engineering portfolio using Kotlin and Jetpack Compose.

## Features

- Material 3 application shell.
- Declarative list of portfolio projects.
- Local selection state for interactive project cards.
- Edge-to-edge responsive layout using Compose layout primitives.

## Technology choices

- **Kotlin:** statically typed language used for Android application development.
- **Jetpack Compose:** declarative UI toolkit; the screen is described as composable functions rather than imperative view manipulation.
- **Material 3:** design system components and theming.
- **Gradle Kotlin DSL:** build configuration written in Kotlin syntax.

## Run locally

1. Install Android Studio, JDK 17 and Android SDK Platform 35.
2. Open this directory (`projects/cipri-mobile`) in Android Studio.
3. Allow Gradle to sync and install any requested SDK components.
4. Start an Android emulator or connect a device with USB debugging enabled.
5. Run the `app` configuration.

Command line (with Android SDK configured and Gradle installed):

```bash
gradle assembleDebug
```

The debug APK is generated under `app/build/outputs/apk/debug/`.

## Current limitations

This is an offline UI demonstration. It has no remote API, login, persistent storage, analytics, push notifications, automated UI tests or iOS target. A successful CI build must be confirmed by the Android workflow; no physical-device validation is claimed by this repository snapshot.

## Next engineering steps

- Introduce MVVM and a repository abstraction.
- Add Room persistence and offline-first state.
- Add Compose UI tests and accessibility checks.
- Add navigation and deep links to the project details.
- Evaluate Kotlin Multiplatform only when a real iOS target is scoped.
