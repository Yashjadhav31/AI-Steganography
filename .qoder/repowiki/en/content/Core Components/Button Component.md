# Button Component

<cite>
**Referenced Files in This Document**
- [Button.js](file://src/components/Button.js)
- [colors.js](file://src/constants/colors.js)
- [useTheme.js](file://src/hooks/useTheme.js)
- [HomeScreen.js](file://src/screens/HomeScreen.js)
- [ImagePreviewScreen.js](file://src/screens/ImagePreviewScreen.js)
- [ResultScreen.js](file://src/screens/ResultScreen.js)
- [HistoryScreen.js](file://src/screens/HistoryScreen.js)
- [App.js](file://App.js)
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

## Introduction
This document provides comprehensive documentation for the Button component used throughout the AI Steganography Detection App. It covers visual appearance, behavior, user interaction patterns, props, styling options, disabled states, variants, and integration patterns with navigation and actions. It also addresses responsive design considerations, accessibility compliance, and theme-based styling customization.

## Project Structure
The Button component is a reusable UI element located under `src/components/Button.js`. It integrates with the theme system via the `useTheme` hook and is consumed across multiple screens for navigation, form submissions, and action confirmations.

```mermaid
graph TB
App["App.js<br/>Main App Container"] --> Home["HomeScreen.js<br/>Primary Actions"]
App --> Preview["ImagePreviewScreen.js<br/>Analysis Actions"]
App --> Result["ResultScreen.js<br/>Navigation & Share"]
App --> History["HistoryScreen.js<br/>Danger Actions"]
Home --> ButtonComp["Button.js<br/>Reusable Button"]
Preview --> ButtonComp
Result --> ButtonComp
History --> ButtonComp
ButtonComp --> ThemeHook["useTheme.js<br/>Theme Provider"]
ThemeHook --> Colors["colors.js<br/>Theme Colors"]
```

**Diagram sources**
- [App.js:23-101](file://App.js#L23-L101)
- [HomeScreen.js:23-140](file://src/screens/HomeScreen.js#L23-L140)
- [ImagePreviewScreen.js:28-200](file://src/screens/ImagePreviewScreen.js#L28-L200)
- [ResultScreen.js:23-137](file://src/screens/ResultScreen.js#L23-L137)
- [HistoryScreen.js:23-200](file://src/screens/HistoryScreen.js#L23-L200)
- [Button.js:23-135](file://src/components/Button.js#L23-L135)
- [useTheme.js:16-79](file://src/hooks/useTheme.js#L16-L79)
- [colors.js:3-93](file://src/constants/colors.js#L3-L93)

**Section sources**
- [Button.js:1-135](file://src/components/Button.js#L1-L135)
- [useTheme.js:16-79](file://src/hooks/useTheme.js#L16-L79)
- [colors.js:3-93](file://src/constants/colors.js#L3-L93)
- [App.js:23-101](file://App.js#L23-L101)

## Core Components
The Button component is a flexible, theme-aware touchable control supporting multiple visual variants and states. It renders either a loading indicator or text with an optional icon, and applies variant-specific styling derived from the active theme.

Key capabilities:
- Variant support: primary, secondary, outline, danger
- Loading state with spinner indicator
- Disabled state with reduced opacity
- Icon support via the icon prop
- Customizable button and text styles via style and textStyle props
- Active opacity for visual feedback

Props summary:
- title: string — Button text label
- onPress: function — Handler invoked on press
- variant: 'primary' | 'secondary' | 'outline' | 'danger'
- loading: boolean — Show spinner instead of text
- disabled: boolean — Disable interaction and reduce opacity
- style: object — Additional button styles
- textStyle: object — Additional text styles
- icon: React node — Optional icon component rendered before text
- colors: object — Theme colors injected by the theme provider

Behavior highlights:
- Uses TouchableOpacity for press interaction and visual feedback
- Applies activeOpacity to provide subtle press feedback
- Adjusts button and text colors based on variant and theme
- Disables interaction when loading or disabled

**Section sources**
- [Button.js:10-33](file://src/components/Button.js#L10-L33)
- [Button.js:23-106](file://src/components/Button.js#L23-L106)
- [Button.js:108-132](file://src/components/Button.js#L108-L132)

## Architecture Overview
The Button component integrates with the theme system to ensure consistent styling across light and dark modes. The App component initializes navigation and theme management, passing theme colors down to screens. Screens consume the Button component for various actions such as navigation, analysis initiation, sharing, and destructive operations.

```mermaid
sequenceDiagram
participant User as "User"
participant Screen as "Screen Component"
participant Button as "Button Component"
participant Theme as "useTheme Hook"
participant Colors as "Theme Colors"
User->>Screen : "Tap Button"
Screen->>Button : "Render with props"
Button->>Theme : "Access colors"
Theme-->>Button : "Provide theme colors"
Button->>Button : "Apply variant styles"
Button->>Screen : "Invoke onPress handler"
Screen-->>User : "Navigate or perform action"
```

**Diagram sources**
- [App.js:28-68](file://App.js#L28-L68)
- [useTheme.js:63-63](file://src/hooks/useTheme.js#L63-L63)
- [colors.js:3-93](file://src/constants/colors.js#L3-L93)
- [Button.js:34-82](file://src/components/Button.js#L34-L82)

## Detailed Component Analysis

### Visual Appearance and Variants
The Button component supports four variants, each with distinct background, border, and text color configurations derived from the active theme:
- Primary: solid background using primary color; white or contrasting text
- Secondary: surface background with border and text matching theme text
- Outline: transparent background with colored border and text
- Danger: solid background using danger color for destructive actions

Disabled and loading states:
- Disabled: reduces opacity for visual indication
- Loading: replaces text with a small spinner; spinner color adapts to variant

Responsive design:
- Minimum width constraint ensures readability and tap targets
- Padding and typography scale consistently across variants
- Icon alignment and spacing maintained via row layout

Accessibility considerations:
- Uses TouchableOpacity for native press feedback
- Text contrast optimized per variant and theme
- Disabled state prevents interaction while maintaining visual clarity

**Section sources**
- [Button.js:34-82](file://src/components/Button.js#L34-L82)
- [Button.js:84-105](file://src/components/Button.js#L84-L105)
- [Button.js:108-132](file://src/components/Button.js#L108-L132)

### Props and Usage Patterns
Props interface and defaults:
- title: string — Required for text label
- onPress: function — Required for interaction
- variant: string — Defaults to 'primary'
- loading: boolean — Defaults to false
- disabled: boolean — Defaults to false
- style: object — Optional additional button styles
- textStyle: object — Optional additional text styles
- icon: React node — Optional icon component
- colors: object — Theme colors passed from parent

Integration patterns across screens:
- Navigation triggers: primary buttons for main actions (e.g., upload, scan another)
- Secondary actions: outline or secondary variants for less prominent actions (e.g., view history, choose different image)
- Destructive actions: danger variant for clearing history
- Loading states: spinner shown during long-running operations (e.g., image analysis)

Usage examples (described):
- Primary button for uploading images on the home screen
- Secondary button for viewing history on the home screen
- Primary button for initiating analysis on the preview screen
- Secondary button for choosing a different image on the preview screen
- Danger button for clearing history on the history screen
- Outline button for sharing results on the result screen

**Section sources**
- [Button.js:10-33](file://src/components/Button.js#L10-L33)
- [HomeScreen.js:80-94](file://src/screens/HomeScreen.js#L80-L94)
- [ImagePreviewScreen.js:181-195](file://src/screens/ImagePreviewScreen.js#L181-L195)
- [ResultScreen.js:113-132](file://src/screens/ResultScreen.js#L113-L132)
- [HistoryScreen.js:165-170](file://src/screens/HistoryScreen.js#L165-L170)

### Component States and Transitions
State-driven rendering:
- Normal: displays text and optional icon
- Loading: displays spinner; text hidden
- Disabled: disables interaction and reduces opacity

Visual transitions:
- Active opacity provides immediate press feedback
- Spinner color adapts to variant for consistent visual language
- Opacity adjustment communicates disabled state

Animation transitions:
- Minimal native animations via TouchableOpacity activeOpacity
- Spinner rotation handled by ActivityIndicator

**Section sources**
- [Button.js:84-105](file://src/components/Button.js#L84-L105)
- [Button.js:91-96](file://src/components/Button.js#L91-L96)
- [Button.js:59-61](file://src/components/Button.js#L59-L61)

### Interaction Patterns and Accessibility
Interaction patterns:
- Touchable area sized for easy tapping
- Visual feedback via activeOpacity
- Disabled state prevents unintended actions during loading

Accessibility compliance:
- Uses native touch interaction suitable for screen readers
- Text contrast optimized per variant and theme
- Disabled state clearly communicates inaccessibility

Keyboard navigation:
- Not applicable for mobile touch interactions; focus management is handled by platform navigation

**Section sources**
- [Button.js:84-90](file://src/components/Button.js#L84-L90)
- [Button.js:59-61](file://src/components/Button.js#L59-L61)

### Styling Customization Through Theme System
Theme integration:
- Colors injected via useTheme hook and passed down to Button
- Variant styling computed from theme colors
- Consistent color palette across light and dark modes

Customization options:
- Override button and text styles via style and textStyle props
- Add icons for contextual meaning
- Adjust sizing and layout via parent containers

**Section sources**
- [useTheme.js:63-63](file://src/hooks/useTheme.js#L63-L63)
- [colors.js:3-93](file://src/constants/colors.js#L3-L93)
- [Button.js:34-82](file://src/components/Button.js#L34-L82)

### Responsive Design Considerations
Responsiveness:
- Minimum width ensures usability on small screens
- Padding maintains comfortable touch targets
- Typography scales appropriately for readability

Layout patterns:
- Full-width buttons for single-action screens
- Gap-based spacing for grouped buttons
- Adaptive sizing via parent container constraints

**Section sources**
- [Button.js:115-115](file://src/components/Button.js#L115-L115)
- [Button.js:110-111](file://src/components/Button.js#L110-L111)
- [HomeScreen.js:202-204](file://src/screens/HomeScreen.js#L202-L204)
- [ImagePreviewScreen.js:268-270](file://src/screens/ImagePreviewScreen.js#L268-L270)
- [ResultScreen.js:187-190](file://src/screens/ResultScreen.js#L187-L190)
- [HistoryScreen.js:246-248](file://src/screens/HistoryScreen.js#L246-L248)

## Architecture Overview

```mermaid
classDiagram
class Button {
+string title
+function onPress
+string variant
+boolean loading
+boolean disabled
+object style
+object textStyle
+ReactNode icon
+object colors
+render() ReactElement
}
class useTheme {
+string theme
+object colors
+function toggleTheme
+function setTheme
+boolean isDark
+boolean isLoading
}
class Colors {
+object light
+object dark
+object CommonColors
+object Gradients
}
Button --> useTheme : "consumes"
useTheme --> Colors : "provides"
```

**Diagram sources**
- [Button.js:23-106](file://src/components/Button.js#L23-L106)
- [useTheme.js:16-79](file://src/hooks/useTheme.js#L16-L79)
- [colors.js:3-93](file://src/constants/colors.js#L3-L93)

## Detailed Component Analysis

### Component Implementation Details
Implementation patterns:
- Conditional styling based on variant and state
- Dynamic color application from theme
- Composition of icon and text within a content container
- TouchableOpacity wrapper for interaction and feedback

Data structures:
- Stylesheet defines base button, text, and content layouts
- Variant-specific style arrays combined with additional styles

Processing logic:
- getButtonStyles computes base and variant styles, then adds disabled/opacity overrides
- getTextStyles selects appropriate text color per variant
- Rendering branches based on loading state

Error handling:
- Disabled/disabled+loading states prevent unintended interactions
- Parent components manage error UI (e.g., alerts) outside Button

Performance implications:
- Minimal re-renders due to pure functional component
- StyleSheet-based styling for efficient updates
- No heavy computations in render path

**Section sources**
- [Button.js:34-82](file://src/components/Button.js#L34-L82)
- [Button.js:84-105](file://src/components/Button.js#L84-L105)
- [Button.js:108-132](file://src/components/Button.js#L108-L132)

### Usage Examples Across Screens
Examples (described):
- Home screen: primary button for upload, secondary button for history
- Preview screen: primary button for analysis with loading state, secondary button for choosing a different image
- Result screen: primary button for scanning another image, secondary button for viewing history, outline button for sharing
- History screen: danger button for clearing history

Integration with navigation:
- Buttons trigger navigation actions via onPress handlers
- Colors passed down from App component through useTheme hook

Integration with forms and actions:
- Loading state prevents duplicate submissions
- Disabled state protects against concurrent actions

**Section sources**
- [HomeScreen.js:80-94](file://src/screens/HomeScreen.js#L80-L94)
- [ImagePreviewScreen.js:181-195](file://src/screens/ImagePreviewScreen.js#L181-L195)
- [ResultScreen.js:113-132](file://src/screens/ResultScreen.js#L113-L132)
- [HistoryScreen.js:165-170](file://src/screens/HistoryScreen.js#L165-L170)
- [App.js:28-68](file://App.js#L28-L68)

### State Machine Representation
```mermaid
stateDiagram-v2
[*] --> Normal
Normal --> Loading : "loading=true"
Normal --> Disabled : "disabled=true"
Loading --> Normal : "loading=false"
Disabled --> Normal : "disabled=false"
Loading --> Disabled : "disabled=true"
Disabled --> Loading : "loading=false"
```

**Diagram sources**
- [Button.js:27-28](file://src/components/Button.js#L27-L28)
- [Button.js:59-61](file://src/components/Button.js#L59-L61)

## Dependency Analysis

```mermaid
graph TB
Button["Button.js"] --> RN_Touchable["TouchableOpacity"]
Button --> RN_Text["Text"]
Button --> RN_Activity["ActivityIndicator"]
Button --> RN_StyleSheet["StyleSheet"]
Button --> RN_View["View"]
Button --> useTheme["useTheme.js"]
useTheme --> Colors["colors.js"]
```

**Diagram sources**
- [Button.js:1-8](file://src/components/Button.js#L1-L8)
- [useTheme.js:16-79](file://src/hooks/useTheme.js#L16-L79)
- [colors.js:3-93](file://src/constants/colors.js#L3-L93)

**Section sources**
- [Button.js:1-8](file://src/components/Button.js#L1-L8)
- [useTheme.js:16-79](file://src/hooks/useTheme.js#L16-L79)
- [colors.js:3-93](file://src/constants/colors.js#L3-L93)

## Performance Considerations
- Keep Button lightweight with minimal props and no heavy computations
- Prefer StyleSheet for consistent performance across variants
- Avoid unnecessary re-renders by memoizing handlers and passing stable references
- Use loading and disabled states to prevent redundant work during async operations

## Troubleshooting Guide
Common issues and resolutions:
- Incorrect colors: Verify theme colors are passed correctly from useTheme hook
- Button not responding: Check disabled and loading props; ensure onPress is provided
- Text not visible: Confirm variant text color matches theme; adjust textStyle if needed
- Spacing issues: Ensure parent container provides adequate padding and width constraints

**Section sources**
- [Button.js:27-32](file://src/components/Button.js#L27-L32)
- [Button.js:84-89](file://src/components/Button.js#L84-L89)
- [useTheme.js:63-63](file://src/hooks/useTheme.js#L63-L63)

## Conclusion
The Button component provides a consistent, theme-aware interface for user interactions across the AI Steganography Detection App. Its variant system, state handling, and integration with the theme provider enable predictable behavior and accessible experiences. By following the documented patterns and guidelines, developers can maintain visual coherence and reliable functionality across diverse screen contexts.