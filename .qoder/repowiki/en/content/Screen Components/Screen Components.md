# Screen Components

<cite>
**Referenced Files in This Document**
- [App.js](file://App.js)
- [HomeScreen.js](file://src/screens/HomeScreen.js)
- [ImagePreviewScreen.js](file://src/screens/ImagePreviewScreen.js)
- [ResultScreen.js](file://src/screens/ResultScreen.js)
- [HistoryScreen.js](file://src/screens/HistoryScreen.js)
- [Button.js](file://src/components/Button.js)
- [ResultCard.js](file://src/components/ResultCard.js)
- [HistoryItem.js](file://src/components/HistoryItem.js)
- [api.js](file://src/services/api.js)
- [storage.js](file://src/services/storage.js)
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
This document provides comprehensive documentation for the screen components of the AI Steganography Detection App. It covers the four main screens—HomeScreen, ImagePreviewScreen, ResultScreen, and HistoryScreen—detailing navigation flows, user interface layouts, state management, service integrations, and the end-to-end analysis workflow from image selection to result display. It also addresses styling, responsive design, accessibility considerations, and error handling strategies.

## Project Structure
The application is structured around a native stack navigator with four primary screens. Each screen composes reusable UI components and integrates with services for analytics and persistent storage. Themes and image picking are managed via dedicated hooks injected into the App shell.

```mermaid
graph TB
subgraph "Navigation Layer"
Home["HomeScreen"]
Preview["ImagePreviewScreen"]
Result["ResultScreen"]
History["HistoryScreen"]
end
subgraph "UI Components"
Btn["Button"]
ResCard["ResultCard"]
HistItem["HistoryItem"]
end
subgraph "Services"
API["api.js"]
Storage["storage.js"]
end
App["App.js"] --> Home
App --> Preview
App --> Result
App --> History
Home --> Btn
Preview --> Btn
Result --> Btn
Result --> ResCard
History --> HistItem
Preview --> API
Preview --> Storage
Result --> API
History --> Storage
```

**Diagram sources**
- [App.js:52-98](file://App.js#L52-L98)
- [HomeScreen.js:38-139](file://src/screens/HomeScreen.js#L38-L139)
- [ImagePreviewScreen.js:119-199](file://src/screens/ImagePreviewScreen.js#L119-L199)
- [ResultScreen.js:71-136](file://src/screens/ResultScreen.js#L71-L136)
- [HistoryScreen.js:175-199](file://src/screens/HistoryScreen.js#L175-L199)
- [Button.js:84-105](file://src/components/Button.js#L84-L105)
- [ResultCard.js:46-98](file://src/components/ResultCard.js#L46-L98)
- [HistoryItem.js:48-85](file://src/components/HistoryItem.js#L48-L85)
- [api.js:55-88](file://src/services/api.js#L55-L88)
- [storage.js:15-53](file://src/services/storage.js#L15-L53)

**Section sources**
- [App.js:52-98](file://App.js#L52-L98)

## Core Components
- HomeScreen: Entry point featuring theme controls, branding, feature highlights, and navigation to History and Image Picker.
- ImagePreviewScreen: Displays selected image, shows metadata, compresses and thumbnails the image, triggers analysis, and navigates to Result.
- ResultScreen: Presents analysis outcome, confidence visualization, image preview, explanation text, and sharing capabilities.
- HistoryScreen: Lists past scans, supports refresh, deletion, and bulk clearing with empty-state guidance.

Key shared patterns:
- All screens receive theme colors via props and apply them consistently.
- Reusable Button component adapts variants and states (loading/disabled).
- ResultScreen composes ResultCard for unified result presentation.
- HistoryScreen composes HistoryItem entries.

**Section sources**
- [HomeScreen.js:13-244](file://src/screens/HomeScreen.js#L13-L244)
- [ImagePreviewScreen.js:20-287](file://src/screens/ImagePreviewScreen.js#L20-L287)
- [ResultScreen.js:15-197](file://src/screens/ResultScreen.js#L15-L197)
- [HistoryScreen.js:16-257](file://src/screens/HistoryScreen.js#L16-L257)
- [Button.js:10-135](file://src/components/Button.js#L10-L135)
- [ResultCard.js:8-169](file://src/components/ResultCard.js#L8-L169)
- [HistoryItem.js:10-138](file://src/components/HistoryItem.js#L10-L138)

## Architecture Overview
The navigation is handled by a native stack navigator. The App component manages theme and image picker hooks, injecting theme colors and navigation actions into each screen. Services encapsulate API communication and local storage operations.

```mermaid
sequenceDiagram
participant App as "App.js"
participant Nav as "Navigator"
participant Home as "HomeScreen"
participant Picker as "useImagePicker"
participant Preview as "ImagePreviewScreen"
participant API as "api.js"
participant Store as "storage.js"
participant Result as "ResultScreen"
App->>Nav : "Create Stack Navigator"
Home->>Picker : "showImagePickerOptions()"
Picker-->>App : "imageUri"
App->>Nav : "navigate('ImagePreview', {imageUri})"
Nav->>Preview : "Render with route.params"
Preview->>Preview : "compressImage() + createThumbnail()"
Preview->>API : "analyzeImage(compressedUri)"
API-->>Preview : "{prediction, confidence}"
Preview->>Store : "saveScan(scanData)"
Preview->>Nav : "replace('Result', {result, imageUri})"
Nav->>Result : "Render with route.params"
```

**Diagram sources**
- [App.js:34-45](file://App.js#L34-L45)
- [App.js:60-97](file://App.js#L60-L97)
- [ImagePreviewScreen.js:53-96](file://src/screens/ImagePreviewScreen.js#L53-L96)
- [api.js:55-88](file://src/services/api.js#L55-L88)
- [storage.js:15-39](file://src/services/storage.js#L15-L39)
- [ResultScreen.js:23-58](file://src/screens/ResultScreen.js#L23-L58)

## Detailed Component Analysis

### HomeScreen
Role and Workflow:
- Serves as the main entry screen with theme toggle, branding, feature list, and primary actions.
- Triggers image picker via injected prop and navigates to History.

Navigation:
- From Home to History via a secondary button.
- From Home to ImagePreview via image picker hook.

State Management:
- No internal state; relies on injected props for theme and navigation.

UI Layout and Styling:
- Uses a centered layout with a prominent logo circle, descriptive cards, and vertically stacked buttons.
- Responsive spacing and typography scales with theme colors.

Accessibility:
- Large touch targets via Button component.
- Color contrast maintained via theme tokens.

Integration:
- Uses ThemeToggle and Button components.
- Integrates with App-level theme and image picker hooks.

**Section sources**
- [HomeScreen.js:13-244](file://src/screens/HomeScreen.js#L13-L244)
- [App.js:60-69](file://App.js#L60-L69)

### ImagePreviewScreen
Role and Workflow:
- Receives imageUri via route params.
- Loads image dimensions on mount.
- Provides compression and thumbnail creation prior to analysis.
- Calls analyzeImage, persists scan data, and navigates to Result.

Navigation:
- Replace current route to Result with result payload and imageUri.
- Go back to previous screen to choose a different image.

State Management:
- Manages isAnalyzing flag for loading state.
- Tracks imageInfo (dimensions) via useState.

Data Handling:
- Uses imageCompression utilities for compression and thumbnail generation.
- Persists scan data with saveScan and navigates with replace to avoid returning to preview.

Error Handling:
- Catches analysis errors and displays an alert.
- Handles missing imageUri gracefully with an error view.

UI Layout and Styling:
- Full-screen safe area with scrollable content.
- Image container sized to screen width; info cards with subtle shadows.
- Loading overlay during analysis.

Accessibility:
- Disabled buttons during analysis to prevent duplicate submissions.
- Informative note about compression.

**Section sources**
- [ImagePreviewScreen.js:20-287](file://src/screens/ImagePreviewScreen.js#L20-L287)
- [api.js:55-88](file://src/services/api.js#L55-L88)
- [storage.js:15-39](file://src/services/storage.js#L15-L39)

### ResultScreen
Role and Workflow:
- Displays analysis result using ResultCard.
- Shows analyzed image preview and contextual explanation.
- Offers actions: scan another image, view history, and share result.

Navigation:
- Navigate to Home to start a new scan.
- Navigate to History to review past scans.

State Management:
- Reads result and imageUri from route params.
- Computes isStego to tailor explanation and styling.

Data Handling:
- Uses Sharing API to share the analyzed image with appropriate MIME type.
- Formats explanation text based on prediction and confidence.

UI Layout and Styling:
- Centered header, prominent ResultCard, image preview section, explanatory card, and grouped action buttons.
- Consistent spacing and card-based design with shadows.

Accessibility:
- Clear semantic labels and sufficient color contrast.
- Share action guarded by availability checks.

**Section sources**
- [ResultScreen.js:15-197](file://src/screens/ResultScreen.js#L15-L197)
- [ResultCard.js:8-169](file://src/components/ResultCard.js#L8-L169)

### HistoryScreen
Role and Workflow:
- Displays a paginated list of scan history loaded from AsyncStorage.
- Supports pull-to-refresh, per-item deletion, and global clear-all.
- Navigates to Result screen with stored result data when an item is tapped.

Navigation:
- Navigate to Result with reconstructed result payload and imageUri.
- Navigate to Home when empty state action is triggered.

State Management:
- Maintains scans array, loading and refreshing flags.
- Uses useFocusEffect to reload data when screen gains focus.

Data Handling:
- Implements getScans, deleteScan, clearHistory, and getHistoryCount.
- Limits history length based on configuration.

UI Layout and Styling:
- FlatList with custom header, empty state, and footer actions.
- Each HistoryItem shows thumbnail, result badge, confidence, and timestamp.

Accessibility:
- Touch targets sized appropriately.
- Empty state provides clear call-to-action.

**Section sources**
- [HistoryScreen.js:16-257](file://src/screens/HistoryScreen.js#L16-L257)
- [storage.js:45-104](file://src/services/storage.js#L45-L104)
- [HistoryItem.js:10-138](file://src/components/HistoryItem.js#L10-L138)

## Dependency Analysis
The screens depend on shared UI components and services. The App component orchestrates navigation and theme injection.

```mermaid
graph LR
App["App.js"] --> Home["HomeScreen"]
App --> Preview["ImagePreviewScreen"]
App --> Result["ResultScreen"]
App --> History["HistoryScreen"]
Home --> Btn["Button"]
Preview --> Btn
Result --> Btn
Result --> ResCard["ResultCard"]
History --> HistItem["HistoryItem"]
Preview --> API["api.js"]
Preview --> Store["storage.js"]
Result --> API
History --> Store
```

**Diagram sources**
- [App.js:52-98](file://App.js#L52-L98)
- [Button.js:84-105](file://src/components/Button.js#L84-L105)
- [ResultCard.js:46-98](file://src/components/ResultCard.js#L46-L98)
- [HistoryItem.js:48-85](file://src/components/HistoryItem.js#L48-L85)
- [api.js:55-88](file://src/services/api.js#L55-L88)
- [storage.js:15-53](file://src/services/storage.js#L15-L53)

**Section sources**
- [App.js:52-98](file://App.js#L52-L98)

## Performance Considerations
- Image Compression: Pre-compression reduces upload size and speeds up API requests. Consider debouncing repeated compressions and caching thumbnails.
- Async Storage: Batch reads/writes for history operations; limit stored items to reduce memory footprint.
- Network Requests: Implement exponential backoff and retry policies for API calls. Cache recent results where appropriate.
- Rendering: Use FlatList efficiently with key extractors and minimal re-renders. Avoid unnecessary deep equality checks in render props.

## Troubleshooting Guide
Common Issues and Resolutions:
- No image selected in preview:
  - The screen renders an error view with a back action. Ensure imageUri is passed from the picker.
- Analysis fails:
  - The screen catches errors and shows an alert. Verify network connectivity and server endpoint configuration.
- Sharing unavailable:
  - The screen checks sharing availability and alerts the user if unsupported.
- History not updating:
  - Use pull-to-refresh or ensure useFocusEffect triggers a reload. Confirm AsyncStorage keys and limits.

**Section sources**
- [ImagePreviewScreen.js:86-96](file://src/screens/ImagePreviewScreen.js#L86-L96)
- [ResultScreen.js:37-58](file://src/screens/ResultScreen.js#L37-L58)
- [HistoryScreen.js:28-51](file://src/screens/HistoryScreen.js#L28-L51)
- [api.js:26-48](file://src/services/api.js#L26-L48)

## Conclusion
The screen components form a cohesive user journey from home selection to analysis and history review. They leverage a consistent theme system, reusable UI components, and robust service integrations for API and storage. The documented navigation flows, state management patterns, and error handling strategies enable maintainable enhancements while preserving a smooth user experience.