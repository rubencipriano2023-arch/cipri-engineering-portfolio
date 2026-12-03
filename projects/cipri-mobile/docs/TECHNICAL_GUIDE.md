# Technical guide

- **Kotlin**: statically typed language for Android and other Kotlin targets.
- **Jetpack Compose**: declarative UI toolkit; the screen is described as composable functions rather than imperative view manipulation.
- **Composable**: a function annotated with `@Composable` that contributes UI.
- **State**: `remember { mutableStateOf(...) }` holds local UI state; changing it causes Compose to recompose affected UI.
- **LazyColumn**: renders a vertically scrolling list efficiently.
- **Material 3**: design components and theming system.

The screen currently uses local in-memory sample data. No personal data, network requests or credentials are involved.
