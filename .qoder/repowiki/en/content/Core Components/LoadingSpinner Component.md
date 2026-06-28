# LoadingSpinner Component

<cite>
**Referenced Files in This Document**
- [LoadingSpinner.js](file://StegDetect/src/components/LoadingSpinner.js)
- [ImagePreviewScreen.js](file://StegDetect/src/screens/ImagePreviewScreen.js)
- [colors.js](file://StegDetect/src/constants/colors.js)
- [config.js](file://StegDetect/src/constants/config.js)
- [api.js](file://StegDetect/src/services/api.js)
- [App.js](file://StegDetect/App.js)
- [useTheme.js](file://StegDetect/src/hooks/useTheme.js)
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
The LoadingSpinner component provides a consistent, theme-aware loading indicator for asynchronous operations across the StegDetect application. It offers two distinct rendering modes: a full-screen modal overlay suitable for long-running operations and an inline spinner for compact loading states within forms or buttons. The component integrates seamlessly with the app’s theme system, ensuring visual consistency across light and dark modes while maintaining accessibility and responsive design.

## Project Structure
The LoadingSpinner component resides in the components directory alongside other UI primitives. It is consumed by screens that perform asynchronous operations, particularly image analysis workflows. The component’s styling and behavior are influenced by the global theme system and configuration constants.

```mermaid
graph TB
subgraph "Components"
LS["LoadingSpinner.js"]
IS["InlineSpinner (exported)"]
end
subgraph "Screens"
IPS["ImagePreviewScreen.js"]
end
subgraph "Theme & Config"
TC["colors.js"]
CFG["config.js"]
end
subgraph "Services"
API["api.js"]
end
subgraph "App Shell"
APP["App.js"]
UTH["useTheme.js"]
end
IPS --> LS
LS --> TC
IPS --> API
APP --> UTH
APP --> IPS
```

**Diagram sources**
- [LoadingSpinner.js:1-113](file://StegDetect/src/components/LoadingSpinner.js#L1-L113)
- [ImagePreviewScreen.js:1-222](file://StegDetect/src/screens/ImagePreviewScreen.js#L1-L222)
- [colors.js:1-93](file://StegDetect/src/constants/colors.js#L1-L93)
- [config.js:1-62](file://StegDetect/src/constants/config.js#L1-L62)
- [api.js:1-116](file://StegDetect/src/services/api.js#L1-L116)
- [App.js:1-102](file://StegDetect/App.js#L1-L102)
- [useTheme.js:1-79](file://StegDetect/src/hooks/useTheme.js#L1-L79)

**Section sources**
- [LoadingSpinner.js:1-113](file://StegDetect/src/components/LoadingSpinner.js#L1-L113)
- [ImagePreviewScreen.js:1-222](file://StegDetect/src/screens/ImagePreviewScreen.js#L1-L222)
- [colors.js:1-93](file://StegDetect/src/constants/colors.js#L1-L93)
- [config.js:1-62](file://StegDetect/src/constants/config.js#L1-L62)
- [api.js:1-116](file://StegDetect/src/services/api.js#L1-L116)
- [App.js:1-102](file://StegDetect/App.js#L1-L102)
- [useTheme.js:1-79](file://StegDetect/src/hooks/useTheme.js#L1-L79)

## Core Components
The LoadingSpinner component exports two primary variants:
- Full-screen modal spinner: Ideal for blocking operations such as image analysis, ensuring the user cannot interact with underlying UI until completion.
- Inline spinner: Lightweight indicator suitable for small loading states within buttons or compact layouts.

Key features:
- Theming: Uses theme-provided colors for overlay, card background, text, and primary accent.
- Conditional rendering: Controlled visibility via a boolean prop; hidden when not visible.
- Accessibility: Integrates with React Native’s ActivityIndicator for platform-appropriate loading visuals.
- Responsive design: Centers itself using absolute fill and adapts to various screen sizes.

Props:
- visible: Boolean controlling spinner visibility.
- text: Optional text label displayed beneath the spinner.
- fullScreen: Boolean toggling modal overlay behavior.
- colors: Theme color object passed down from the app shell.
- style: Optional additional styles applied to the spinner container.

InlineSpinner props:
- text: Optional text label for inline usage.
- colors: Theme color object for consistent theming.

**Section sources**
- [LoadingSpinner.js:10-71](file://StegDetect/src/components/LoadingSpinner.js#L10-L71)

## Architecture Overview
The LoadingSpinner participates in a typical async operation flow:
- An action triggers an asynchronous process (e.g., image analysis).
- A state variable controls the spinner’s visibility.
- The spinner renders either as a full-screen overlay or inline, depending on context.
- On completion or error, the state resets, hiding the spinner and displaying results.

```mermaid
sequenceDiagram
participant User as "User"
participant Screen as "ImagePreviewScreen"
participant Spinner as "LoadingSpinner"
participant API as "api.js"
participant Theme as "useTheme.js"
User->>Screen : Tap "Analyze Image"
Screen->>Screen : Set isAnalyzing=true
Screen->>Spinner : Render with visible=true, fullScreen=true
Screen->>API : analyzeImage(imageUri)
API-->>Screen : Promise resolves/rejects
Screen->>Screen : Set isAnalyzing=false
Screen->>Spinner : Render with visible=false
Screen-->>User : Show result or error
```

**Diagram sources**
- [ImagePreviewScreen.js:53-96](file://StegDetect/src/screens/ImagePreviewScreen.js#L53-L96)
- [LoadingSpinner.js:19-54](file://StegDetect/src/components/LoadingSpinner.js#L19-L54)
- [api.js:55-88](file://StegDetect/src/services/api.js#L55-L88)
- [useTheme.js:62-63](file://StegDetect/src/hooks/useTheme.js#L62-L63)

## Detailed Component Analysis

### Visual Appearance and Animation Patterns
- Full-screen modal: The spinner appears centered over the entire screen with a semi-transparent overlay and a card-shaped container featuring rounded corners and subtle shadows. The ActivityIndicator uses a large size and the primary theme color.
- Inline spinner: Minimalist layout with a small ActivityIndicator and optional text, aligned horizontally for compact usage.
- Animation: The modal uses a fade animation type for smooth transitions when appearing/disappearing.

Styling highlights:
- Absolute fill centering ensures consistent placement across devices.
- Z-index prevents underlying UI interactions during full-screen mode.
- Shadow and elevation provide depth for the card container.

**Section sources**
- [LoadingSpinner.js:73-110](file://StegDetect/src/components/LoadingSpinner.js#L73-L110)

### Props and Configuration
- visible: Defaults to true; when false, the inline variant returns null, and the modal variant remains hidden.
- text: Optional label displayed below the spinner; omitted when empty.
- fullScreen: When true, wraps content in a transparent modal with fade animation.
- colors: Expects an object with overlay, card, text, and primary fields for consistent theming.
- style: Allows overriding container styles for special cases.

InlineSpinner:
- text: Optional label for inline contexts.
- colors: Theme colors for consistent styling.

**Section sources**
- [LoadingSpinner.js:19-25](file://StegDetect/src/components/LoadingSpinner.js#L19-L25)
- [LoadingSpinner.js:62-71](file://StegDetect/src/components/LoadingSpinner.js#L62-L71)

### Usage Examples

#### Example 1: Full-Screen Loading During Image Analysis
- Triggered when the user initiates image analysis.
- The screen sets a state variable to true before calling the analysis function and resets it in a finally block.
- The LoadingSpinner is rendered with fullScreen enabled and displays a contextual message.

```mermaid
flowchart TD
Start(["User taps Analyze"]) --> SetState["Set isAnalyzing=true"]
SetState --> RenderFS["Render LoadingSpinner(fullScreen=true)"]
RenderFS --> CallAPI["Call analyzeImage(imageUri)"]
CallAPI --> Success{"API success?"}
Success --> |Yes| ResetState["Set isAnalyzing=false"]
Success --> |No| ResetState
ResetState --> HideSpinner["Hide spinner and show result/error"]
```

**Diagram sources**
- [ImagePreviewScreen.js:53-96](file://StegDetect/src/screens/ImagePreviewScreen.js#L53-L96)
- [LoadingSpinner.js:39-53](file://StegDetect/src/components/LoadingSpinner.js#L39-L53)
- [api.js:55-88](file://StegDetect/src/services/api.js#L55-L88)

**Section sources**
- [ImagePreviewScreen.js:121-127](file://StegDetect/src/screens/ImagePreviewScreen.js#L121-L127)
- [ImagePreviewScreen.js:53-96](file://StegDetect/src/screens/ImagePreviewScreen.js#L53-L96)

#### Example 2: Inline Loading Within a Button
- While the inline spinner is exported, the primary usage pattern shown in the codebase is the full-screen modal variant.
- Inline usage would involve rendering the InlineSpinner alongside text within a button or form field.

**Section sources**
- [LoadingSpinner.js:62-71](file://StegDetect/src/components/LoadingSpinner.js#L62-L71)

### Integration Patterns with Async Operations
- State-driven visibility: The spinner’s visibility is controlled by a boolean state variable that is toggled around async operations.
- Error handling: The finally block ensures the spinner is hidden regardless of success or failure.
- Navigation integration: After successful analysis, the screen navigates to the result screen, replacing the preview screen.

**Section sources**
- [ImagePreviewScreen.js:53-96](file://StegDetect/src/screens/ImagePreviewScreen.js#L53-L96)

### Conditional Rendering and User Feedback
- Conditional rendering: The inline variant returns null when hidden, preventing unnecessary DOM nodes.
- User feedback: The contextual text helps users understand what is happening during the operation.
- Non-blocking UX: Full-screen mode prevents accidental user interactions during critical operations.

**Section sources**
- [LoadingSpinner.js:51](file://StegDetect/src/components/LoadingSpinner.js#L51)
- [ImagePreviewScreen.js:121-127](file://StegDetect/src/screens/ImagePreviewScreen.js#L121-L127)

### Responsive Design and Accessibility
- Responsive: Absolute fill centering and minimum width ensure the spinner remains centered and readable across screen sizes.
- Accessibility: Uses ActivityIndicator, which is accessible by default on React Native platforms.

**Section sources**
- [LoadingSpinner.js:74-85](file://StegDetect/src/components/LoadingSpinner.js#L74-L85)

### Customization and Brand Consistency
- Theming: Colors are derived from the theme system, enabling consistent branding across light/dark modes.
- Extensibility: Additional styles can be passed via the style prop for minor adjustments.

**Section sources**
- [colors.js:3-77](file://StegDetect/src/constants/colors.js#L3-L77)
- [useTheme.js:62-63](file://StegDetect/src/hooks/useTheme.js#L62-L63)
- [LoadingSpinner.js:27-28](file://StegDetect/src/components/LoadingSpinner.js#L27-L28)

## Dependency Analysis
The LoadingSpinner depends on:
- React Native primitives for rendering and theming.
- The theme system for color values.
- Optional modal behavior for full-screen overlays.

```mermaid
graph LR
LS["LoadingSpinner.js"] --> RN["React Native Core"]
LS --> TC["colors.js"]
LS --> CFG["config.js"]
LS --> API["api.js"]
LS --> APP["App.js"]
LS --> UTH["useTheme.js"]
```

**Diagram sources**
- [LoadingSpinner.js:1-8](file://StegDetect/src/components/LoadingSpinner.js#L1-L8)
- [colors.js:1-93](file://StegDetect/src/constants/colors.js#L1-L93)
- [config.js:1-62](file://StegDetect/src/constants/config.js#L1-L62)
- [api.js:1-116](file://StegDetect/src/services/api.js#L1-L116)
- [App.js:1-102](file://StegDetect/App.js#L1-L102)
- [useTheme.js:1-79](file://StegDetect/src/hooks/useTheme.js#L1-L79)

**Section sources**
- [LoadingSpinner.js:1-8](file://StegDetect/src/components/LoadingSpinner.js#L1-L8)
- [colors.js:1-93](file://StegDetect/src/constants/colors.js#L1-L93)
- [config.js:1-62](file://StegDetect/src/constants/config.js#L1-L62)
- [api.js:1-116](file://StegDetect/src/services/api.js#L1-L116)
- [App.js:1-102](file://StegDetect/App.js#L1-L102)
- [useTheme.js:1-79](file://StegDetect/src/hooks/useTheme.js#L1-L79)

## Performance Considerations
- Rendering cost: The inline variant is lightweight; the modal variant adds a single overlay node but benefits from minimal re-renders due to state toggling.
- Animation smoothness: Fade animation is efficient and appropriate for overlay transitions.
- Network-bound operations: Long-running operations (e.g., image analysis) benefit from full-screen overlays to prevent redundant user actions.

[No sources needed since this section provides general guidance]

## Troubleshooting Guide
Common issues and resolutions:
- Spinner not visible: Ensure the visible prop is true and the state variable is toggled correctly around async operations.
- Incorrect colors: Verify the colors object passed to the component matches the theme structure.
- Modal not covering screen: Confirm the overlay background color and z-index are applied via the theme.

**Section sources**
- [LoadingSpinner.js:19-25](file://StegDetect/src/components/LoadingSpinner.js#L19-L25)
- [colors.js:3-77](file://StegDetect/src/constants/colors.js#L3-L77)

## Conclusion
The LoadingSpinner component delivers a robust, theme-aware loading experience tailored for StegDetect’s asynchronous workflows. Its dual-mode design supports both prominent full-screen overlays and subtle inline indicators, integrating cleanly with the app’s theme system and navigation flow. By following the usage patterns demonstrated in the image analysis workflow, developers can ensure consistent user feedback and optimal UX during long-running operations.

[No sources needed since this section summarizes without analyzing specific files]

## Appendices

### Props Reference
- Full-screen spinner:
  - visible: Boolean
  - text: String
  - fullScreen: Boolean
  - colors: Object (overlay, card, text, primary)
  - style: Object
- Inline spinner:
  - text: String
  - colors: Object (primary, textSecondary)

**Section sources**
- [LoadingSpinner.js:19-25](file://StegDetect/src/components/LoadingSpinner.js#L19-L25)
- [LoadingSpinner.js:62-71](file://StegDetect/src/components/LoadingSpinner.js#L62-L71)

### Usage Guidelines
- Prefer full-screen overlay for operations that require exclusive focus (e.g., image analysis).
- Use inline spinner for short, non-blocking operations within forms or buttons.
- Always reset visibility state in a finally block to guarantee cleanup.
- Provide contextual text to inform users about the current operation.

**Section sources**
- [ImagePreviewScreen.js:53-96](file://StegDetect/src/screens/ImagePreviewScreen.js#L53-L96)
- [LoadingSpinner.js:39-53](file://StegDetect/src/components/LoadingSpinner.js#L39-L53)