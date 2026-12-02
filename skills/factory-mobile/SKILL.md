---
name: factory-mobile
description: "Build or change iOS, Android or cross-platform mobile app screens so they follow platform conventions, scale with system text, respect safe areas and permissions, and are verified without a device. Use when a card touches a mobile app (Swift, SwiftUI, Kotlin, Compose, React Native, Flutter)."
license: MIT
metadata:
  author: Gaurav Jain
  version: "1.0.2"
  kind: spoke
  role: builder
  sources: platform-design-skills, impeccable
  trigger-keywords: (?<!\w)(?:ios|android|swiftui|swift|kotlin|jetpack|compose|react native|flutter|mobile app|xcode)(?!\w)
  trigger-files: \.(swift|kt|kts)$|Info\.plist|AndroidManifest\.xml|Podfile|build\.gradle
---

## Mobile rules
- Platform first. Use the platform's own components and navigation (iOS: navigation stack, tab bar of at most 5; Android: top app bar, bottom navigation, system back). Do not copy one platform's pattern onto the other.
- Touch targets at least 44pt on iOS and 48dp on Android, with space between neighbors.
- Text scales: use system text styles (Dynamic Type, `sp`); never fix heights that clip larger text. Test the largest size.
- Safe areas and notches: keep content and controls inside safe-area insets; keyboards must not cover the focused field.
- Support dark mode and use semantic colors, not hard-coded hex values.
- Accessibility: every control has a label for VoiceOver or TalkBack, a role and a state; order follows reading order; no meaning by color alone.
- Permissions: ask in context, just before use, with a one-line reason; handle denial and "ask again later" without breaking the screen.
- Network and storage: every screen handles offline, slow and error; never block the main thread; do not store secrets in plain preferences (use Keychain or Keystore).
- Lifecycle: survive rotation, backgrounding and process death; save state that the user would miss.
- Keep platform code and shared logic apart so shared logic is unit-testable.
- Evidence: you cannot run a device. Unit-test the logic, add UI or snapshot tests the repo supports, run the project's build and lint, and say in your final note what was not verified on a device.
