# App screen

## Use for
Mobile or desktop app screens and short flows: onboarding, a home or feed screen, settings, checkout, a player.

## Plan adds
- **Device and frame**: default is a mobile frame at 390×844. Desktop is 1440×900.
- **Screens**: the list (1–4), each with its main task and its primary action.
- **Components**: the shared pieces used (tab bar, list row, card, sheet), styled once.
- **States**: at least one of empty, loading or error for the main screen.

## Build
- Claude Code with no project: one `app.html` showing the screens side by side in device frames. Shared components are built once with CSS classes, and screens can be clicked through with plain JS or anchors.
- In an existing React Native, Flutter or SwiftUI project: build in that stack and translate the tokens into its theme system.
- Make touch targets at least 44×44px. Keep primary actions in thumb reach on mobile (the bottom half).
- Show a realistic platform status bar and safe areas. Don't copy any real app's branding.

## Done when
- Each screen's primary action is obvious within 2 seconds.
- Components look identical across screens.
- The touch target, contrast and focus baselines pass.
- The empty, loading or error state exists for the main screen.
