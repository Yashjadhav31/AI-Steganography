# ThemeToggle Component

<cite>
**Referenced Files in This Document**
- [ThemeToggle.js](file://StegDetect/src/components/ThemeToggle.js)
- [useTheme.js](file://StegDetect/src/hooks/useTheme.js)
- [colors.js](file://StegDetect/src/constants/colors.js)
- [storage.js](file://StegDetect/src/services/storage.js)
- [config.js](file://StegDetect/src/constants/config.js)
- [App.js](file://StegDetect/App.js)
- [HomeScreen.js](file://StegDetect/src/screens/HomeScreen.js)
- [package.json](file://StegDetect/package.json)
</cite>

## Table of Contents
1. [Introduction](#introduction)
2. [Project Structure](#project-structure)
3. [Core Components](#core-components)
4. [Architecture Overview](#architecture-overview)
5. [Detailed Component Analysis](#detailed-component-analysis)
6. [Dependency Analysis](#dependency-analysis)
7. [Performance Considerations](#performance-considerations)
8. [Troubleshooting Guide](#troubleshooting-guide)
9. [Conclusion](#conclusion)
10. [Appendices](#appendices)

## Introduction
The ThemeToggle component provides a compact, accessible control for switching between light and dark themes. It renders a circular button with a sun/moon emoji that flips based on the current theme state. The component integrates with the global theme system to propagate theme changes across the application while persisting user preferences using AsyncStorage.

## Project Structure
The ThemeToggle component is part of a modular architecture where theme management is centralized in a custom hook and shared across screens via props. The component relies on theme colors, icons, and persistence utilities.

```mermaid
graph TB
App["App.js<br/>Navigation Container"] --> Home["HomeScreen.js<br/>Props: colors, isDark, toggleTheme"]
Home --> ThemeToggle["ThemeToggle.js<br/>Props: isDark, onToggle, colors"]
ThemeToggle --> useTheme["useTheme.js<br/>Hook: theme, colors, toggleTheme"]
useTheme --> storage["storage.js<br/>AsyncStorage: getTheme/saveTheme"]
useTheme --> colors["colors.js<br/>Theme colors: light/dark"]
storage --> config["config.js<br/>STORAGE_KEYS.THEME"]
```

**Diagram sources**
- [App.js:23-101](file://StegDetect/App.js#L23-L101)
- [HomeScreen.js:23-140](file://StegDetect/src/screens/HomeScreen.js#L23-L140)
- [ThemeToggle.js:17-33](file://StegDetect/src/components/ThemeToggle.js#L17-L33)
- [useTheme.js:16-76](file://StegDetect/src/hooks/useTheme.js#L16-L76)
- [storage.js:125-145](file://StegDetect/src/services/storage.js#L125-L145)
- [colors.js:3-77](file://StegDetect/src/constants/colors.js#L3-L77)
- [config.js:38-42](file://StegDetect/src/constants/config.js#L38-L42)

**Section sources**
- [App.js:23-101](file://StegDetect/App.js#L23-L101)
- [HomeScreen.js:23-140](file://StegDetect/src/screens/HomeScreen.js#L23-L140)
- [ThemeToggle.js:17-33](file://StegDetect/src/components/ThemeToggle.js#L17-L33)
- [useTheme.js:16-76](file://StegDetect/src/hooks/useTheme.js#L16-L76)
- [storage.js:125-145](file://StegDetect/src/services/storage.js#L125-L145)
- [colors.js:3-77](file://StegDetect/src/constants/colors.js#L3-L77)
- [config.js:38-42](file://StegDetect/src/constants/config.js#L38-L42)

## Core Components
- ThemeToggle: A minimal, circular button that displays a sun or moon emoji depending on the current theme. It accepts theme state, a toggle handler, theme colors, and optional styling.
- useTheme: A custom hook that manages theme state, loads persisted preferences, applies system color scheme defaults, and exposes theme-aware colors and toggle functions.
- Colors: A constant module defining theme-specific color palettes for light and dark modes.
- storage: Utilities for persisting and retrieving theme preferences using AsyncStorage with typed keys.
- App: The root component that initializes navigation and passes theme props to screens.
- HomeScreen: Demonstrates ThemeToggle usage with proper prop forwarding and layout integration.

**Section sources**
- [ThemeToggle.js:17-33](file://StegDetect/src/components/ThemeToggle.js#L17-L33)
- [useTheme.js:16-76](file://StegDetect/src/hooks/useTheme.js#L16-L76)
- [colors.js:3-77](file://StegDetect/src/constants/colors.js#L3-L77)
- [storage.js:125-145](file://StegDetect/src/services/storage.js#L125-L145)
- [App.js:23-101](file://StegDetect/App.js#L23-L101)
- [HomeScreen.js:23-140](file://StegDetect/src/screens/HomeScreen.js#L23-L140)

## Architecture Overview
The ThemeToggle participates in a unidirectional data flow:
- App initializes theme via useTheme and passes theme props down to HomeScreen.
- HomeScreen renders ThemeToggle with current theme state and the toggle handler.
- ThemeToggle triggers the onToggle callback when pressed.
- The toggle handler updates theme state and persists the preference to AsyncStorage.
- The updated theme propagates through the app via the shared theme hook.

```mermaid
sequenceDiagram
participant User as "User"
participant App as "App.js"
participant Home as "HomeScreen.js"
participant Toggle as "ThemeToggle.js"
participant Hook as "useTheme.js"
participant Store as "storage.js"
participant Config as "config.js"
User->>Toggle : "Tap Theme Toggle"
Toggle->>Hook : "toggleTheme()"
Hook->>Hook : "setTheme(newTheme)"
Hook->>Store : "saveTheme(theme)"
Store->>Config : "STORAGE_KEYS.THEME"
Store-->>Hook : "Persisted"
Hook-->>App : "Updated theme/colors"
App-->>Home : "Re-render with new colors"
Home-->>Toggle : "Re-render with new isDark"
```

**Diagram sources**
- [App.js:28-67](file://StegDetect/App.js#L28-L67)
- [HomeScreen.js:42-46](file://StegDetect/src/screens/HomeScreen.js#L42-L46)
- [ThemeToggle.js:25-26](file://StegDetect/src/components/ThemeToggle.js#L25-L26)
- [useTheme.js:57-60](file://StegDetect/src/hooks/useTheme.js#L57-L60)
- [storage.js:125-145](file://StegDetect/src/services/storage.js#L125-L145)
- [config.js:39-41](file://StegDetect/src/constants/config.js#L39-L41)

## Detailed Component Analysis

### ThemeToggle Component
- Purpose: Provides a visual and interactive control to switch between light and dark themes.
- Props:
  - isDark: Boolean indicating current theme state.
  - onToggle: Callback invoked when the toggle is pressed.
  - colors: Theme color palette object containing card and border colors.
  - style: Optional additional styles for the container.
- Behavior:
  - Renders a circular TouchableOpacity with rounded corners and subtle shadow.
  - Displays a sun emoji when isDark is false and a moon emoji when true.
  - Uses activeOpacity to provide tactile feedback on press.
- Styling:
  - Fixed dimensions (44x44) with centered icon.
  - Dynamic background and border derived from theme colors.
  - Subtle shadow for depth on both platforms.

```mermaid
classDiagram
class ThemeToggle {
+boolean isDark
+function onToggle
+object colors
+object style
+render() ThemeToggle
}
class Styles {
+object container
+object icon
}
ThemeToggle --> Styles : "uses"
```

**Diagram sources**
- [ThemeToggle.js:17-33](file://StegDetect/src/components/ThemeToggle.js#L17-L33)
- [ThemeToggle.js:35-52](file://StegDetect/src/components/ThemeToggle.js#L35-L52)

**Section sources**
- [ThemeToggle.js:17-33](file://StegDetect/src/components/ThemeToggle.js#L17-L33)
- [ThemeToggle.js:35-52](file://StegDetect/src/components/ThemeToggle.js#L35-L52)

### Theme Management Hook (useTheme)
- Responsibilities:
  - Load saved theme preference on mount; fallback to system color scheme if none exists.
  - Expose theme state, computed colors, toggle function, and loading state.
  - Persist theme changes to AsyncStorage.
- Key Functions:
  - setTheme(newTheme): Updates state and saves to storage.
  - toggleTheme(): Switches between 'light' and 'dark'.
  - colors: Selects the appropriate palette based on current theme.
  - isDark: Boolean flag for dark mode detection.
- Error Handling:
  - Catches and logs errors during theme loading/saving without crashing the app.
- Dependencies:
  - Colors for theme palettes.
  - storage.getTheme/saveTheme for persistence.
  - useColorScheme for system preference.

```mermaid
flowchart TD
Start(["Mount useTheme"]) --> LoadSaved["Load saved theme from AsyncStorage"]
LoadSaved --> HasSaved{"Saved theme exists?"}
HasSaved --> |Yes| ApplySaved["Set theme to saved value"]
HasSaved --> |No| UseSystem["Set theme to system color scheme"]
ApplySaved --> Ready["Theme ready"]
UseSystem --> Ready
Ready --> Toggle["toggleTheme() called"]
Toggle --> ComputeNew["Compute new theme"]
ComputeNew --> Persist["saveTheme(newTheme)"]
Persist --> Update["Update state and colors"]
Update --> Propagate["Propagate to components"]
```

**Diagram sources**
- [useTheme.js:25-44](file://StegDetect/src/hooks/useTheme.js#L25-L44)
- [useTheme.js:57-60](file://StegDetect/src/hooks/useTheme.js#L57-L60)
- [useTheme.js:47-54](file://StegDetect/src/hooks/useTheme.js#L47-L54)

**Section sources**
- [useTheme.js:16-76](file://StegDetect/src/hooks/useTheme.js#L16-L76)

### Theme Persistence (AsyncStorage)
- Keys:
  - THEME: Used to store the user's preferred theme ('light' or 'dark').
- Operations:
  - saveTheme(theme): Writes the theme string to AsyncStorage.
  - getTheme(): Reads the stored theme string or returns null.
- Integration:
  - Called by useTheme.setTheme to persist changes.
  - Accessed by useTheme.loadTheme on initialization.

```mermaid
sequenceDiagram
participant Hook as "useTheme.js"
participant Store as "storage.js"
participant Async as "AsyncStorage"
Hook->>Store : "saveTheme(theme)"
Store->>Async : "setItem(THEME, theme)"
Hook->>Store : "getTheme()"
Store->>Async : "getItem(THEME)"
Async-->>Store : "theme string or null"
Store-->>Hook : "theme or null"
```

**Diagram sources**
- [storage.js:125-145](file://StegDetect/src/services/storage.js#L125-L145)
- [config.js:39-41](file://StegDetect/src/constants/config.js#L39-L41)

**Section sources**
- [storage.js:125-145](file://StegDetect/src/services/storage.js#L125-L145)
- [config.js:39-41](file://StegDetect/src/constants/config.js#L39-L41)

### Theme Colors and Palettes
- Light Palette:
  - Backgrounds: light surfaces and cards.
  - Text: dark primary text with muted secondary text.
  - UI elements: light borders and dividers.
  - Buttons: white text on primary color backgrounds.
- Dark Palette:
  - Backgrounds: deep dark surfaces and cards.
  - Text: light primary text with muted secondary text.
  - UI elements: darker borders and dividers.
  - Buttons: white text on primary color backgrounds.
- Common Colors:
  - Transparent, white, and black for consistent usage across themes.

```mermaid
classDiagram
class Colors {
+object light
+object dark
+object CommonColors
+object Gradients
}
class LightPalette {
+string background
+string surface
+string card
+string text
+string textSecondary
+string primary
+string border
+string buttonText
}
class DarkPalette {
+string background
+string surface
+string card
+string text
+string textSecondary
+string primary
+string border
+string buttonText
}
Colors --> LightPalette : "defines"
Colors --> DarkPalette : "defines"
```

**Diagram sources**
- [colors.js:3-77](file://StegDetect/src/constants/colors.js#L3-L77)

**Section sources**
- [colors.js:3-77](file://StegDetect/src/constants/colors.js#L3-L77)

### Integration with Global Theme System
- App Initialization:
  - App.js obtains theme state and colors from useTheme and sets StatusBar style based on isDark.
  - Passes colors, isDark, and toggleTheme to HomeScreen via screen options.
- Screen Integration:
  - HomeScreen renders ThemeToggle in the header area and forwards theme props to child components.
- Propagation:
  - Theme changes update colors used by all styled components, ensuring consistent theming across the app.

```mermaid
graph TB
App["App.js<br/>useTheme()"] --> StatusBar["StatusBar style"]
App --> Home["HomeScreen.js<br/>colors, isDark, toggleTheme"]
Home --> Toggle["ThemeToggle.js<br/>isDark, onToggle, colors"]
Toggle --> Hook["useTheme.js<br/>toggleTheme()"]
Hook --> Store["storage.js<br/>saveTheme()"]
```

**Diagram sources**
- [App.js:28-67](file://StegDetect/App.js#L28-L67)
- [HomeScreen.js:42-46](file://StegDetect/src/screens/HomeScreen.js#L42-L46)
- [ThemeToggle.js:25-26](file://StegDetect/src/components/ThemeToggle.js#L25-L26)
- [useTheme.js:57-60](file://StegDetect/src/hooks/useTheme.js#L57-L60)
- [storage.js:125-145](file://StegDetect/src/services/storage.js#L125-L145)

**Section sources**
- [App.js:28-67](file://StegDetect/App.js#L28-L67)
- [HomeScreen.js:42-46](file://StegDetect/src/screens/HomeScreen.js#L42-L46)
- [ThemeToggle.js:25-26](file://StegDetect/src/components/ThemeToggle.js#L25-L26)
- [useTheme.js:57-60](file://StegDetect/src/hooks/useTheme.js#L57-L60)
- [storage.js:125-145](file://StegDetect/src/services/storage.js#L125-L145)

## Dependency Analysis
- External Dependencies:
  - AsyncStorage for persistent theme storage.
  - React Native's useColorScheme for system preference detection.
- Internal Dependencies:
  - ThemeToggle depends on Colors for dynamic styling.
  - useTheme depends on Colors, storage utilities, and React hooks.
  - App and HomeScreen depend on useTheme for theme props.

```mermaid
graph TB
ThemeToggle["ThemeToggle.js"] --> Colors["colors.js"]
useTheme["useTheme.js"] --> Colors
useTheme --> Storage["storage.js"]
App["App.js"] --> useTheme
Home["HomeScreen.js"] --> useTheme
Home --> ThemeToggle
```

**Diagram sources**
- [ThemeToggle.js:17-33](file://StegDetect/src/components/ThemeToggle.js#L17-L33)
- [useTheme.js:16-76](file://StegDetect/src/hooks/useTheme.js#L16-L76)
- [colors.js:3-77](file://StegDetect/src/constants/colors.js#L3-L77)
- [storage.js:125-145](file://StegDetect/src/services/storage.js#L125-L145)
- [App.js:28-67](file://StegDetect/App.js#L28-L67)
- [HomeScreen.js:42-46](file://StegDetect/src/screens/HomeScreen.js#L42-L46)

**Section sources**
- [ThemeToggle.js:17-33](file://StegDetect/src/components/ThemeToggle.js#L17-L33)
- [useTheme.js:16-76](file://StegDetect/src/hooks/useTheme.js#L16-L76)
- [colors.js:3-77](file://StegDetect/src/constants/colors.js#L3-L77)
- [storage.js:125-145](file://StegDetect/src/services/storage.js#L125-L145)
- [App.js:28-67](file://StegDetect/App.js#L28-L67)
- [HomeScreen.js:42-46](file://StegDetect/src/screens/HomeScreen.js#L42-L46)

## Performance Considerations
- Efficient Rendering:
  - ThemeToggle uses a small fixed-size button with minimal re-renders.
  - useCallback in useTheme prevents unnecessary re-renders of toggle/setTheme functions.
- Persistence:
  - AsyncStorage operations are lightweight and performed asynchronously to avoid blocking the UI thread.
- Memory:
  - Theme palettes are static objects; no heavy computations occur on theme changes.
- Recommendations:
  - Avoid frequent theme toggles in rapid succession to minimize AsyncStorage writes.
  - Consider debouncing theme changes if integrating with other real-time features.

[No sources needed since this section provides general guidance]

## Troubleshooting Guide
- Theme Not Persisting:
  - Verify AsyncStorage availability and STORAGE_KEYS.THEME correctness.
  - Check for errors thrown during saveTheme/getTheme operations.
- Theme Defaults Incorrectly Applied:
  - Confirm useColorScheme returns a valid value or that saved theme exists.
  - Ensure Colors object includes both light and dark palettes.
- Visual Inconsistencies:
  - Confirm ThemeToggle receives the latest colors and isDark props from HomeScreen/App.
  - Verify StatusBar style updates correctly with isDark.

**Section sources**
- [storage.js:125-145](file://StegDetect/src/services/storage.js#L125-L145)
- [useTheme.js:25-44](file://StegDetect/src/hooks/useTheme.js#L25-L44)
- [colors.js:3-77](file://StegDetect/src/constants/colors.js#L3-L77)
- [App.js:53](file://StegDetect/App.js#L53)

## Conclusion
The ThemeToggle component offers a clean, accessible, and efficient way to manage theme switching. Its integration with the useTheme hook ensures consistent theme propagation across the app, while AsyncStorage persistence guarantees user preferences are maintained between sessions. The component’s minimal footprint and reliance on theme-aware colors make it easy to maintain and extend.

[No sources needed since this section summarizes without analyzing specific files]

## Appendices

### Accessibility Compliance
- Screen Reader Support:
  - Provide an accessibility label describing the current theme state (e.g., "Switch to dark mode" or "Switch to light mode") and the action (e.g., "Toggle theme").
  - Use an accessibility hint describing the effect of the toggle (e.g., "Toggles between light and dark themes").
- Keyboard Navigation:
  - Ensure the button is focusable and can be activated via Enter or Spacebar.
  - Provide visible focus indicators for keyboard users.
- Contrast and Readability:
  - Maintain sufficient contrast between foreground and background colors in both themes.
  - Ensure the icon size and spacing meet touch target requirements.

[No sources needed since this section provides general guidance]

### Responsive Design Considerations
- Touch Target Size:
  - The 44x44 button meets standard touch target guidelines for mobile devices.
- Adaptive Styling:
  - ThemeToggle dynamically adapts to theme colors; ensure layouts accommodate potential size changes if customizing dimensions.
- Platform Differences:
  - Shadow and elevation properties are platform-specific; verify visual consistency across iOS and Android.

[No sources needed since this section provides general guidance]

### Usage Examples and Best Practices
- Basic Implementation:
  - Render ThemeToggle in the header area of your main screen.
  - Pass isDark, onToggle, and colors from useTheme to ThemeToggle.
- State Persistence:
  - Rely on useTheme.setTheme to persist theme changes automatically.
  - Avoid manually writing to AsyncStorage; delegate to the hook.
- Visual Feedback:
  - Use activeOpacity to indicate press feedback.
  - Consider adding a brief animation or transition if integrating with other UI elements.
- Consistent Theming:
  - Always pass colors from useTheme to child components to maintain theme consistency.
  - Update StatusBar style based on isDark for seamless system integration.

**Section sources**
- [HomeScreen.js:42-46](file://StegDetect/src/screens/HomeScreen.js#L42-L46)
- [useTheme.js:47-60](file://StegDetect/src/hooks/useTheme.js#L47-L60)
- [App.js:53](file://StegDetect/App.js#L53)