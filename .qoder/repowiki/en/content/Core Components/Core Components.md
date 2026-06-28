# Core Components

<cite>
**Referenced Files in This Document**
- [Button.js](file://StegDetect/src/components/Button.js)
- [ResultCard.js](file://StegDetect/src/components/ResultCard.js)
- [ThemeToggle.js](file://StegDetect/src/components/ThemeToggle.js)
- [LoadingSpinner.js](file://StegDetect/src/components/LoadingSpinner.js)
- [HistoryItem.js](file://StegDetect/src/components/HistoryItem.js)
- [colors.js](file://StegDetect/src/constants/colors.js)
- [useTheme.js](file://StegDetect/src/hooks/useTheme.js)
- [useImagePicker.js](file://StegDetect/src/hooks/useImagePicker.js)
- [App.js](file://StegDetect/App.js)
- [HomeScreen.js](file://StegDetect/src/screens/HomeScreen.js)
- [ResultScreen.js](file://StegDetect/src/screens/ResultScreen.js)
- [HistoryScreen.js](file://StegDetect/src/screens/HistoryScreen.js)
- [config.js](file://StegDetect/src/constants/config.js)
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
This document provides comprehensive documentation for the core UI components of the AI Steganography Detection App. It focuses on five reusable components: Button, ResultCard, ThemeToggle, LoadingSpinner, and HistoryItem. For each component, we describe visual appearance, behavior, user interaction patterns, props/attributes, events, customization options, usage examples, states/animations/transitions, responsive design considerations, accessibility compliance, and styling customization through the theme system. We explain component composition patterns and how components work together to create cohesive user experiences.

## Project Structure
The UI components are located under src/components and integrate with screens, hooks, and constants. The theme system is centralized in useTheme.js and colors.js, while configuration constants live in config.js. Components receive theme colors via props and are consumed by screens such as HomeScreen, ResultScreen, and HistoryScreen.

```mermaid
graph TB
subgraph "App Shell"
App["App.js"]
end
subgraph "Screens"
Home["HomeScreen.js"]
Result["ResultScreen.js"]
History["HistoryScreen.js"]
end
subgraph "Components"
Btn["Button.js"]
ResCard["ResultCard.js"]
ThemeTog["ThemeToggle.js"]
Loader["LoadingSpinner.js"]
HistItem["HistoryItem.js"]
end
subgraph "Hooks"
UseTheme["useTheme.js"]
UseImg["useImagePicker.js"]
end
subgraph "Constants"
Colors["colors.js"]
Config["config.js"]
end
App --> Home
App --> Result
App --> History
Home --> Btn
Home --> ThemeTog
Result --> ResCard
Result --> Btn
History --> HistItem
History --> Btn
Btn --> Colors
ResCard --> Colors
ThemeTog --> Colors
Loader --> Colors
HistItem --> Colors
App --> UseTheme
App --> UseImg
UseTheme --> Colors
```

**Diagram sources**
- [App.js:23-101](file://StegDetect/App.js#L23-L101)
- [HomeScreen.js:23-140](file://StegDetect/src/screens/HomeScreen.js#L23-L140)
- [ResultScreen.js:23-137](file://StegDetect/src/screens/ResultScreen.js#L23-L137)
- [HistoryScreen.js:23-200](file://StegDetect/src/screens/HistoryScreen.js#L23-L200)
- [Button.js:23-106](file://StegDetect/src/components/Button.js#L23-L106)
- [ResultCard.js:16-99](file://StegDetect/src/components/ResultCard.js#L16-L99)
- [ThemeToggle.js:17-33](file://StegDetect/src/components/ThemeToggle.js#L17-L33)
- [LoadingSpinner.js:19-54](file://StegDetect/src/components/LoadingSpinner.js#L19-L54)
- [HistoryItem.js:18-85](file://StegDetect/src/components/HistoryItem.js#L18-L85)
- [useTheme.js:16-76](file://StegDetect/src/hooks/useTheme.js#L16-L76)
- [useImagePicker.js:16-160](file://StegDetect/src/hooks/useImagePicker.js#L16-L160)
- [colors.js:3-93](file://StegDetect/src/constants/colors.js#L3-L93)
- [config.js:3-62](file://StegDetect/src/constants/config.js#L3-L62)

**Section sources**
- [App.js:23-101](file://StegDetect/App.js#L23-L101)
- [HomeScreen.js:23-140](file://StegDetect/src/screens/HomeScreen.js#L23-L140)
- [ResultScreen.js:23-137](file://StegDetect/src/screens/ResultScreen.js#L23-L137)
- [HistoryScreen.js:23-200](file://StegDetect/src/screens/HistoryScreen.js#L23-L200)
- [colors.js:3-93](file://StegDetect/src/constants/colors.js#L3-L93)
- [useTheme.js:16-76](file://StegDetect/src/hooks/useTheme.js#L16-L76)
- [config.js:3-62](file://StegDetect/src/constants/config.js#L3-L62)

## Core Components
This section introduces each component’s purpose, props, behavior, and integration patterns.

- Button
  - Purpose: Unified control element for actions with variants, icons, loading states, and disabled states.
  - Props: title, onPress, variant, loading, disabled, style, textStyle, icon, colors.
  - Behavior: Applies variant-specific styles, disables interaction during loading, and renders an ActivityIndicator when loading.
  - Integration: Used across HomeScreen, ResultScreen, and HistoryScreen.

- ResultCard
  - Purpose: Displays prediction outcome with confidence percentage, visual result color, and progress bar.
  - Props: prediction, confidence, colors.
  - Behavior: Determines result type (stego vs normal), formats confidence, and renders descriptive text and progress bar.
  - Integration: Rendered on ResultScreen.

- ThemeToggle
  - Purpose: Switches between light and dark modes with a compact circular button.
  - Props: isDark, onToggle, colors, style.
  - Behavior: Toggles theme on press and displays appropriate emoji icon.
  - Integration: Positioned in HomeScreen header.

- LoadingSpinner
  - Purpose: Provides loading feedback with modal overlay or inline variants.
  - Props: visible, text, fullScreen, colors, style.
  - Variants: Full-screen modal and inline spinner.
  - Behavior: Conditionally renders modal or inline spinner; applies overlay and card backgrounds from theme.
  - Integration: Used during image analysis and preview transitions.

- HistoryItem
  - Purpose: Represents a single scan entry in the history list with thumbnail, result badge, confidence, and timestamp.
  - Props: item, onPress, colors.
  - Behavior: Computes result color, formats timestamps, and renders a touchable row with arrow indicator.
  - Integration: Used in HistoryScreen list.

**Section sources**
- [Button.js:10-106](file://StegDetect/src/components/Button.js#L10-L106)
- [ResultCard.js:8-99](file://StegDetect/src/components/ResultCard.js#L8-L99)
- [ThemeToggle.js:8-33](file://StegDetect/src/components/ThemeToggle.js#L8-L33)
- [LoadingSpinner.js:10-71](file://StegDetect/src/components/LoadingSpinner.js#L10-L71)
- [HistoryItem.js:10-85](file://StegDetect/src/components/HistoryItem.js#L10-L85)

## Architecture Overview
The components are theme-aware and receive colors via props. The App orchestrates navigation and theme management, passing colors and handlers down to screens. Screens compose multiple components to form cohesive pages.

```mermaid
sequenceDiagram
participant App as "App.js"
participant Nav as "NavigationContainer"
participant Home as "HomeScreen.js"
participant Btn as "Button.js"
participant ThemeTog as "ThemeToggle.js"
participant Hook as "useTheme.js"
App->>Hook : Initialize theme
Hook-->>App : {theme, colors, toggleTheme}
App->>Nav : Render screens with colors
Nav->>Home : Render HomeScreen
Home->>Btn : Render primary/secondary buttons
Home->>ThemeTog : Render theme toggle
ThemeTog->>Hook : onToggle -> toggleTheme()
Hook-->>App : Update theme and colors
App-->>Home : Pass updated colors
```

**Diagram sources**
- [App.js:23-101](file://StegDetect/App.js#L23-L101)
- [HomeScreen.js:23-140](file://StegDetect/src/screens/HomeScreen.js#L23-L140)
- [Button.js:23-106](file://StegDetect/src/components/Button.js#L23-L106)
- [ThemeToggle.js:17-33](file://StegDetect/src/components/ThemeToggle.js#L17-L33)
- [useTheme.js:16-76](file://StegDetect/src/hooks/useTheme.js#L16-L76)

## Detailed Component Analysis

### Button
- Visual appearance
  - Rounded rectangular shape with shadow.
  - Variant-specific background and border: primary, secondary, outline, danger.
  - Text color adapts by variant; disabled/loading reduces opacity.
  - Optional icon placed alongside text.
- Behavior
  - onPress triggers only when not disabled or loading.
  - loading prop switches content to ActivityIndicator with variant-aware color.
  - activeOpacity controls visual feedback on press.
- Props
  - title: string, required.
  - onPress: function, required.
  - variant: 'primary' | 'secondary' | 'outline' | 'danger'.
  - loading: boolean.
  - disabled: boolean.
  - style: object (additional container styles).
  - textStyle: object (additional text styles).
  - icon: React node.
  - colors: object (theme colors).
- Events
  - onPress: invoked on press when enabled and not loading.
- Customization
  - Use variant to match context (e.g., danger for destructive actions).
  - Add icon for contextual cues.
  - Extend style/textStyle for layout and typography adjustments.
- Usage examples
  - Primary action on HomeScreen: [HomeScreen.js:80-85](file://StegDetect/src/screens/HomeScreen.js#L80-L85)
  - Secondary action on HomeScreen: [HomeScreen.js:87-93](file://StegDetect/src/screens/HomeScreen.js#L87-L93)
  - Outline share button on ResultScreen: [ResultScreen.js:127-132](file://StegDetect/src/screens/ResultScreen.js#L127-L132)
- States and transitions
  - Normal -> Pressed (activeOpacity).
  - Normal -> Disabled (opacity reduced).
  - Normal -> Loading (content replaced by spinner).
- Accessibility
  - Uses TouchableOpacity with activeOpacity; ensure sufficient contrast against theme backgrounds.
- Responsive design
  - Padding and min-width ensure touch targets meet minimum size guidelines.
- Integration patterns
  - Receives colors from parent screens; integrates with icons and text styling.

```mermaid
flowchart TD
Start(["Button rendered"]) --> CheckVariant["Apply variant styles"]
CheckVariant --> CheckDisabled{"Disabled or Loading?"}
CheckDisabled --> |Yes| ReduceOpacity["Reduce opacity"]
CheckDisabled --> |No| Enabled["Enabled"]
Enabled --> OnPress["onPress handler"]
OnPress --> End(["Interaction complete"])
ReduceOpacity --> End
```

**Diagram sources**
- [Button.js:34-106](file://StegDetect/src/components/Button.js#L34-L106)

**Section sources**
- [Button.js:10-106](file://StegDetect/src/components/Button.js#L10-L106)
- [HomeScreen.js:80-93](file://StegDetect/src/screens/HomeScreen.js#L80-L93)
- [ResultScreen.js:113-132](file://StegDetect/src/screens/ResultScreen.js#L113-L132)

### ResultCard
- Visual appearance
  - Centered card with rounded corners and subtle shadow.
  - Large result icon with colored circle background.
  - Title and subtitle with variant-specific colors.
  - Confidence label/value pair and progress bar sized by percentage.
  - Descriptive text indicating confidence interpretation.
- Behavior
  - Determines result type from prediction text.
  - Formats confidence to percentage and maps to descriptive label.
  - Applies variant colors for icon, title, and progress bar.
- Props
  - prediction: string, required.
  - confidence: number (0–1), required.
  - colors: object (theme colors).
- Events
  - None; purely presentational.
- Customization
  - Colors drive all visual accents; adjust theme for branding.
- Usage examples
  - Rendered on ResultScreen: [ResultScreen.js:83-87](file://StegDetect/src/screens/ResultScreen.js#L83-L87)
- States and transitions
  - Static presentation; no internal state.
- Accessibility
  - Ensure sufficient color contrast between icon, text, and backgrounds.
- Responsive design
  - Fixed-size elements with proportional progress bar; works across devices.
- Integration patterns
  - Consumed by ResultScreen to display analysis outcomes.

```mermaid
flowchart TD
Start(["Render ResultCard"]) --> ParsePred["Parse prediction text"]
ParsePred --> IsStego{"Is Stego?"}
IsStego --> |Yes| ApplyStego["Set stego colors"]
IsStego --> |No| ApplyNormal["Set normal colors"]
ApplyStego --> FormatConf["Format confidence %"]
ApplyNormal --> FormatConf
FormatConf --> RenderUI["Render icon, title, subtitle,<br/>progress bar, description"]
RenderUI --> End(["Card displayed"])
```

**Diagram sources**
- [ResultCard.js:16-99](file://StegDetect/src/components/ResultCard.js#L16-L99)

**Section sources**
- [ResultCard.js:8-99](file://StegDetect/src/components/ResultCard.js#L8-L99)
- [ResultScreen.js:83-87](file://StegDetect/src/screens/ResultScreen.js#L83-L87)

### ThemeToggle
- Visual appearance
  - Circular button with border and subtle shadow.
  - Displays emoji icon representing current theme (sun for light, moon for dark).
- Behavior
  - Calls onToggle when pressed; toggles between light and dark themes.
- Props
  - isDark: boolean, required.
  - onToggle: function, required.
  - colors: object (theme colors).
  - style: object (optional).
- Events
  - onToggle: invoked on press.
- Customization
  - Style prop allows positioning and sizing adjustments.
- Usage examples
  - HomeScreen header: [HomeScreen.js:42-46](file://StegDetect/src/screens/HomeScreen.js#L42-L46)
- States and transitions
  - Immediate toggle on press; reflected in subsequent component rendering.
- Accessibility
  - Touch target size meets minimum requirements; ensure icon is recognizable.
- Responsive design
  - Fixed size suitable for header area.
- Integration patterns
  - Controlled by useTheme hook; updates global theme and colors.

```mermaid
sequenceDiagram
participant User as "User"
participant ThemeTog as "ThemeToggle.js"
participant Hook as "useTheme.js"
User->>ThemeTog : Press toggle
ThemeTog->>Hook : onToggle()
Hook-->>ThemeTog : toggleTheme()
Hook-->>App : Update theme and colors
App-->>ThemeTog : Pass updated colors
```

**Diagram sources**
- [ThemeToggle.js:17-33](file://StegDetect/src/components/ThemeToggle.js#L17-L33)
- [useTheme.js:56-60](file://StegDetect/src/hooks/useTheme.js#L56-L60)

**Section sources**
- [ThemeToggle.js:8-33](file://StegDetect/src/components/ThemeToggle.js#L8-L33)
- [HomeScreen.js:42-46](file://StegDetect/src/screens/HomeScreen.js#L42-L46)
- [useTheme.js:56-60](file://StegDetect/src/hooks/useTheme.js#L56-L60)

### LoadingSpinner
- Visual appearance
  - Modal overlay with centered spinner and optional text.
  - Inline spinner variant for small contexts.
- Behavior
  - Full-screen mode uses Modal with fade animation.
  - Inline variant displays activity indicator and optional text.
  - Overlay and card backgrounds adapt to theme.
- Props
  - visible: boolean (default true).
  - text: string (default 'Loading...').
  - fullScreen: boolean (default false).
  - colors: object (theme colors).
  - style: object (optional).
- Variants
  - Full-screen modal: [LoadingSpinner.js:39-49](file://StegDetect/src/components/LoadingSpinner.js#L39-L49)
  - Inline spinner: [LoadingSpinner.js:62-71](file://StegDetect/src/components/LoadingSpinner.js#L62-L71)
- Customization
  - Adjust colors for overlay and card background.
  - Modify text and style for inline variant.
- Usage examples
  - Inline spinner usage: [ResultScreen.js:127-132](file://StegDetect/src/screens/ResultScreen.js#L127-L132) (via Button loading state).
- States and transitions
  - Visible -> Hidden (when visible=false).
  - Full-screen modal appears/disappears with animation.
- Accessibility
  - Provide meaningful text for screen readers; consider aria-live regions if extending.
- Responsive design
  - Full-screen overlay adapts to device size; inline variant scales with text.
- Integration patterns
  - Used during long-running operations; combined with Button loading state.

```mermaid
flowchart TD
Start(["LoadingSpinner mounted"]) --> CheckFullScreen{"fullScreen?"}
CheckFullScreen --> |Yes| Modal["Render Modal with spinner"]
CheckFullScreen --> |No| CheckVisible{"visible?"}
CheckVisible --> |No| Null["Return null"]
CheckVisible --> |Yes| Inline["Render inline spinner"]
Modal --> End(["Overlay displayed"])
Inline --> End
Null --> End
```

**Diagram sources**
- [LoadingSpinner.js:19-71](file://StegDetect/src/components/LoadingSpinner.js#L19-L71)

**Section sources**
- [LoadingSpinner.js:10-71](file://StegDetect/src/components/LoadingSpinner.js#L10-L71)
- [ResultScreen.js:127-132](file://StegDetect/src/screens/ResultScreen.js#L127-L132)

### HistoryItem
- Visual appearance
  - Horizontal row with thumbnail, result badge, confidence, and timestamp.
  - Right-aligned arrow indicator.
- Behavior
  - Computes result color and background based on prediction.
  - Formats timestamp to readable date/time strings.
  - Triggers onPress with item data.
- Props
  - item: object, required (contains prediction, confidence, timestamp, image URIs).
  - onPress: function, optional.
  - colors: object (theme colors).
- Events
  - onPress: invoked with item when row is pressed.
- Customization
  - Colors control badges, text, and arrows.
- Usage examples
  - Rendered in HistoryScreen list: [HistoryScreen.js:117-123](file://StegDetect/src/screens/HistoryScreen.js#L117-L123)
- States and transitions
  - Static presentation; triggers navigation on press.
- Accessibility
  - Ensure sufficient contrast for badge and text; consider adding accessibility labels.
- Responsive design
  - Flexible layout adapts to varying text lengths.
- Integration patterns
  - Drives navigation to ResultScreen with scan data.

```mermaid
sequenceDiagram
participant User as "User"
participant HistItem as "HistoryItem.js"
participant History as "HistoryScreen.js"
participant Nav as "Navigation"
User->>HistItem : Press row
HistItem->>History : onPress(item)
History->>Nav : navigate('Result', {result, imageUri})
Nav-->>User : Show ResultScreen
```

**Diagram sources**
- [HistoryItem.js:18-85](file://StegDetect/src/components/HistoryItem.js#L18-L85)
- [HistoryScreen.js:107-115](file://StegDetect/src/screens/HistoryScreen.js#L107-L115)

**Section sources**
- [HistoryItem.js:10-85](file://StegDetect/src/components/HistoryItem.js#L10-L85)
- [HistoryScreen.js:117-123](file://StegDetect/src/screens/HistoryScreen.js#L117-L123)

## Dependency Analysis
- Theme system
  - useTheme manages theme state, persists preferences, and exposes colors.
  - colors.js defines light/dark palettes and common colors.
- Component dependencies
  - All components consume colors via props.
  - Button depends on ActivityIndicator for loading state.
  - ResultCard depends on theme colors for result visuals.
  - ThemeToggle depends on useTheme for toggling.
  - HistoryItem depends on theme colors and navigation.
- Screen integrations
  - HomeScreen composes Button and ThemeToggle.
  - ResultScreen composes ResultCard and Button.
  - HistoryScreen composes HistoryItem and Button.

```mermaid
graph LR
UseTheme["useTheme.js"] --> Colors["colors.js"]
App["App.js"] --> UseTheme
Home["HomeScreen.js"] --> Btn["Button.js"]
Home --> ThemeTog["ThemeToggle.js"]
Result["ResultScreen.js"] --> ResCard["ResultCard.js"]
Result --> Btn
History["HistoryScreen.js"] --> HistItem["HistoryItem.js"]
History --> Btn
Btn --> Colors
ResCard --> Colors
ThemeTog --> Colors
HistItem --> Colors
```

**Diagram sources**
- [useTheme.js:16-76](file://StegDetect/src/hooks/useTheme.js#L16-L76)
- [colors.js:3-93](file://StegDetect/src/constants/colors.js#L3-L93)
- [App.js:23-101](file://StegDetect/App.js#L23-L101)
- [HomeScreen.js:23-140](file://StegDetect/src/screens/HomeScreen.js#L23-L140)
- [ResultScreen.js:23-137](file://StegDetect/src/screens/ResultScreen.js#L23-L137)
- [HistoryScreen.js:23-200](file://StegDetect/src/screens/HistoryScreen.js#L23-L200)
- [Button.js:23-106](file://StegDetect/src/components/Button.js#L23-L106)
- [ResultCard.js:16-99](file://StegDetect/src/components/ResultCard.js#L16-L99)
- [ThemeToggle.js:17-33](file://StegDetect/src/components/ThemeToggle.js#L17-L33)
- [HistoryItem.js:18-85](file://StegDetect/src/components/HistoryItem.js#L18-L85)

**Section sources**
- [useTheme.js:16-76](file://StegDetect/src/hooks/useTheme.js#L16-L76)
- [colors.js:3-93](file://StegDetect/src/constants/colors.js#L3-L93)
- [App.js:23-101](file://StegDetect/App.js#L23-L101)
- [HomeScreen.js:23-140](file://StegDetect/src/screens/HomeScreen.js#L23-L140)
- [ResultScreen.js:23-137](file://StegDetect/src/screens/ResultScreen.js#L23-L137)
- [HistoryScreen.js:23-200](file://StegDetect/src/screens/HistoryScreen.js#L23-L200)

## Performance Considerations
- Button
  - Minimal re-renders; pass memoized handlers to avoid unnecessary updates.
  - Prefer outline variant for less prominent actions to reduce visual weight.
- ResultCard
  - Computation is lightweight; ensure prediction and confidence are precomputed upstream.
- ThemeToggle
  - Toggle is fast; keep re-renders minimal by memoizing onToggle.
- LoadingSpinner
  - Full-screen modal adds overlay; use sparingly to avoid blocking UI.
  - Inline spinner is lightweight; ideal for short operations.
- HistoryItem
  - FlatList handles virtualization; ensure item keys are stable and unique.

[No sources needed since this section provides general guidance]

## Troubleshooting Guide
- Button not responding
  - Verify disabled and loading props are not preventing interaction.
  - Ensure onPress is passed and not undefined.
- Button text color unreadable
  - Confirm variant choice aligns with theme; adjust variant or colors.
- ResultCard shows incorrect result
  - Ensure prediction text contains expected keywords (e.g., 'stego' substring).
- ThemeToggle not changing
  - Confirm onToggle is bound to useTheme.toggleTheme.
  - Check that colors prop is passed down from App.
- LoadingSpinner not visible
  - For inline variant, ensure visible is true.
  - For full-screen modal, confirm animationType and transparency settings.
- HistoryItem missing data
  - Verify item contains required fields: prediction, confidence, timestamp, image URIs.

**Section sources**
- [Button.js:59-106](file://StegDetect/src/components/Button.js#L59-L106)
- [ResultCard.js:16-43](file://StegDetect/src/components/ResultCard.js#L16-L43)
- [ThemeToggle.js:17-33](file://StegDetect/src/components/ThemeToggle.js#L17-L33)
- [LoadingSpinner.js:19-54](file://StegDetect/src/components/LoadingSpinner.js#L19-L54)
- [HistoryItem.js:18-85](file://StegDetect/src/components/HistoryItem.js#L18-L85)

## Conclusion
The core UI components are designed around a consistent theme system, enabling cohesive visuals across light and dark modes. They support flexible customization via props and integrate seamlessly with screens and hooks. By following the usage patterns and accessibility considerations outlined above, developers can build reliable, responsive, and accessible user experiences.

[No sources needed since this section summarizes without analyzing specific files]

## Appendices

### Props Reference Summary
- Button
  - title, onPress, variant, loading, disabled, style, textStyle, icon, colors
- ResultCard
  - prediction, confidence, colors
- ThemeToggle
  - isDark, onToggle, colors, style
- LoadingSpinner
  - visible, text, fullScreen, colors, style
- HistoryItem
  - item, onPress, colors

**Section sources**
- [Button.js:23-33](file://StegDetect/src/components/Button.js#L23-L33)
- [ResultCard.js:16](file://StegDetect/src/components/ResultCard.js#L16)
- [ThemeToggle.js:17](file://StegDetect/src/components/ThemeToggle.js#L17)
- [LoadingSpinner.js:19-25](file://StegDetect/src/components/LoadingSpinner.js#L19-L25)
- [HistoryItem.js:18](file://StegDetect/src/components/HistoryItem.js#L18)

### Theming and Colors
- Light and dark palettes define backgrounds, surfaces, cards, text, borders, overlays, and status colors.
- Gradients are available for advanced UI elements.
- useTheme selects palette based on current theme and system preference, persisting user choice.

**Section sources**
- [colors.js:3-93](file://StegDetect/src/constants/colors.js#L3-L93)
- [useTheme.js:16-76](file://StegDetect/src/hooks/useTheme.js#L16-L76)

### Configuration Constants
- API endpoints, timeouts, and file size limits.
- Image compression settings and thumbnail sizes.
- Storage keys for AsyncStorage.
- App metadata and animation durations.

**Section sources**
- [config.js:3-62](file://StegDetect/src/constants/config.js#L3-L62)