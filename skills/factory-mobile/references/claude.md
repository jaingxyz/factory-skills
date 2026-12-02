# Mobile: full checklist (for Claude builders)

## Platform conventions
- iOS: large titles for top-level screens, back swipe from the edge, sheets for focused tasks, swipe actions in lists, Dynamic Type, SF Symbols, system colors, haptics only for confirmation.
- Android: Material 3 components, top app bar with up and overflow menu, bottom navigation for 3-5 destinations, predictive back, dynamic color, drawing under system bars while honoring window insets.
- Cross-platform frameworks: keep one design language per platform where users notice (navigation, dialogs, pickers, back behavior).

## Layout and input
- 44pt / 48dp touch targets; 8pt spacing between adjacent targets; thumb-reachable primary actions on large phones.
- Insets for status bar, notch, home indicator and keyboard; scroll content above the keyboard.
- Support landscape and tablets when the app is not locked to portrait; test the smallest and largest phone sizes.

## Accessibility
- Labels, hints and traits (VoiceOver) / content descriptions and roles (TalkBack); logical focus order; announce dynamic changes; support bold text and reduced motion; no gestures without an alternative.

## Data and permissions
- Request permissions at the moment of need with a one-line purpose; explain what is lost if denied and offer settings.
- Cache for offline reading; queue writes; show sync state; retry with backoff; never block on the network at launch.
- Secrets and tokens in Keychain/Keystore; no secrets in logs, crash reports or screenshots.

## Verification
- Unit tests for view models and logic; UI tests for the main flow where the project has a harness; snapshot tests for key screens.
- Run the project's build, lint and tests; say clearly that no device or simulator run happened if so.
