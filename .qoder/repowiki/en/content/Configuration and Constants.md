# Configuration and Constants

<cite>
**Referenced Files in This Document**
- [config.js](file://src/constants/config.js)
- [colors.js](file://src/constants/colors.js)
- [api.js](file://src/services/api.js)
- [storage.js](file://src/services/storage.js)
- [imageCompression.js](file://src/utils/imageCompression.js)
- [useTheme.js](file://src/hooks/useTheme.js)
- [ThemeToggle.js](file://src/components/ThemeToggle.js)
- [App.js](file://App.js)
- [HomeScreen.js](file://src/screens/HomeScreen.js)
- [HistoryScreen.js](file://src/screens/HistoryScreen.js)
- [Button.js](file://src/components/Button.js)
- [app.json](file://app.json)
- [package.json](file://package.json)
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
This document explains the configuration and constants system used by the AI Steganography Detection App. It covers how API endpoints, image processing parameters, storage keys, and application metadata are organized and consumed across the app. It also documents the theme system (color schemes, dark/light mode, and UI components), environment-specific settings, runtime configuration updates, validation and defaults, and internationalization considerations.

## Project Structure
The configuration system is centralized under a dedicated constants module and consumed by services, hooks, and UI components. The app’s build-time metadata is defined in the manifest file.

```mermaid
graph TB
subgraph "Constants"
CFG["src/constants/config.js"]
CLR["src/constants/colors.js"]
end
subgraph "Services"
API["src/services/api.js"]
STG["src/services/storage.js"]
IMG["src/utils/imageCompression.js"]
end
subgraph "Hooks"
UTH["src/hooks/useTheme.js"]
end
subgraph "UI"
BTN["src/components/Button.js"]
TGL["src/components/ThemeToggle.js"]
HOM["src/screens/HomeScreen.js"]
HIS["src/screens/HistoryScreen.js"]
end
subgraph "App"
APP["App.js"]
MAN["app.json"]
PKG["package.json"]
end
CFG --> API
CFG --> IMG
CFG --> STG
CLR --> UTH
CLR --> BTN
CLR --> TGL
UTH --> APP
API --> APP
STG --> HIS
IMG --> HOM
HOM --> APP
HIS --> APP
```

**Diagram sources**
- [config.js](file://src/constants/config.js)
- [colors.js](file://src/constants/colors.js)
- [api.js](file://src/services/api.js)
- [storage.js](file://src/services/storage.js)
- [imageCompression.js](file://src/utils/imageCompression.js)
- [useTheme.js](file://src/hooks/useTheme.js)
- [ThemeToggle.js](file://src/components/ThemeToggle.js)
- [Button.js](file://src/components/Button.js)
- [HomeScreen.js](file://src/screens/HomeScreen.js)
- [HistoryScreen.js](file://src/screens/HistoryScreen.js)
- [App.js](file://App.js)
- [app.json](file://app.json)
- [package.json](file://package.json)

**Section sources**
- [config.js](file://src/constants/config.js)
- [colors.js](file://src/constants/colors.js)
- [api.js](file://src/services/api.js)
- [storage.js](file://src/services/storage.js)
- [imageCompression.js](file://src/utils/imageCompression.js)
- [useTheme.js](file://src/hooks/useTheme.js)
- [ThemeToggle.js](file://src/components/ThemeToggle.js)
- [Button.js](file://src/components/Button.js)
- [HomeScreen.js](file://src/screens/HomeScreen.js)
- [HistoryScreen.js](file://src/screens/HistoryScreen.js)
- [App.js](file://App.js)
- [app.json](file://app.json)
- [package.json](file://package.json)

## Core Components
- Configuration constants define API endpoints, timeouts, file size limits, image processing parameters, storage keys, and app metadata.
- Color constants define theme-aware palettes and gradients.
- Services consume configuration for network requests, storage, and image processing.
- Hooks manage theme state and persist preferences.
- UI components use theme colors and variants.

Key responsibilities:
- Centralized configuration: constants are exported and imported where needed.
- Theme management: theme state is loaded from persistent storage and synchronized with system preferences.
- Validation and defaults: services validate API responses and enforce defaults for UI and storage.

**Section sources**
- [config.js](file://src/constants/config.js)
- [colors.js](file://src/constants/colors.js)
- [api.js](file://src/services/api.js)
- [storage.js](file://src/services/storage.js)
- [imageCompression.js](file://src/utils/imageCompression.js)
- [useTheme.js](file://src/hooks/useTheme.js)

## Architecture Overview
The configuration architecture follows a layered approach:
- Constants layer defines immutable configuration.
- Services layer consumes constants for runtime behavior.
- Hooks layer manages state derived from constants and persists user preferences.
- UI layer renders based on theme colors and configuration-driven metadata.

```mermaid
sequenceDiagram
participant UI as "UI Component"
participant Hook as "useTheme"
participant Store as "AsyncStorage"
participant Cfg as "config.js"
participant Col as "colors.js"
UI->>Hook : Request theme state
Hook->>Store : getTheme()
Store-->>Hook : "light"|"dark"|null
Hook->>Cfg : Resolve system preference fallback
Hook->>Col : Select Colors[theme]
Col-->>Hook : Colors object
Hook-->>UI : {theme, colors, isDark}
UI->>Hook : toggleTheme()
Hook->>Store : saveTheme(theme)
Store-->>Hook : OK
Hook-->>UI : Updated theme and colors
```

**Diagram sources**
- [useTheme.js](file://src/hooks/useTheme.js)
- [storage.js](file://src/services/storage.js)
- [config.js](file://src/constants/config.js)
- [colors.js](file://src/constants/colors.js)

## Detailed Component Analysis

### Configuration Constants
The constants module organizes configuration into cohesive groups:
- API configuration: base URL, endpoints, timeouts, and file size limits.
- Image configuration: resizing, compression quality, output format, and thumbnail sizing.
- Storage keys: AsyncStorage keys for history and theme.
- App settings: maximum history items, app name, and version.
- Animation durations: standardized timing values.

Best practices:
- Group related settings to improve readability and reduce cross-file coupling.
- Use descriptive keys and comments for environment-specific guidance.
- Keep defaults aligned with service-layer expectations (e.g., timeouts, file sizes).

**Section sources**
- [config.js](file://src/constants/config.js)

### Theme System
The theme system integrates system preferences, persistent storage, and UI rendering:
- System preference detection via platform APIs.
- Persistent theme storage using AsyncStorage keys.
- Dynamic color selection based on current theme.
- UI components styled with theme-aware tokens.

Implementation highlights:
- Theme hook loads saved theme or falls back to system preference.
- Theme toggle switches between light and dark modes and persists the choice.
- UI components receive theme colors and apply them consistently.

```mermaid
classDiagram
class Colors {
+light
+dark
+CommonColors
+Gradients
}
class useTheme {
+theme : "light"|"dark"
+colors : Object
+isDark : boolean
+toggleTheme()
+setTheme(theme)
+isLoading : boolean
}
class ThemeToggle {
+props : isDark, onToggle, colors, style
}
Colors <.. useTheme : "selects"
useTheme --> ThemeToggle : "provides"
```

**Diagram sources**
- [colors.js](file://src/constants/colors.js)
- [useTheme.js](file://src/hooks/useTheme.js)
- [ThemeToggle.js](file://src/components/ThemeToggle.js)

**Section sources**
- [colors.js](file://src/constants/colors.js)
- [useTheme.js](file://src/hooks/useTheme.js)
- [ThemeToggle.js](file://src/components/ThemeToggle.js)
- [App.js](file://App.js)

### API Configuration and Runtime Updates
The API client is configured from constants and supports runtime updates:
- Base URL and timeout are set from configuration.
- Interceptors log requests and responses and normalize errors.
- Endpoint paths are defined centrally and used in service methods.
- A runtime setter allows updating the base URL for settings scenarios.

Validation and defaults:
- Response shape is validated before returning results.
- Error messages are normalized for user-friendly feedback.
- Default base URL and endpoint paths ensure predictable behavior.

```mermaid
sequenceDiagram
participant UI as "HomeScreen"
participant API as "api.js"
participant AX as "Axios Instance"
participant CFG as "config.js"
UI->>API : analyzeImage(imageUri)
API->>CFG : Read BASE_URL, ENDPOINTS
API->>AX : post(ENDPOINTS.PREDICT, FormData)
AX-->>API : Response
API->>API : Validate response shape
API-->>UI : {prediction, confidence}
```

**Diagram sources**
- [api.js](file://src/services/api.js)
- [config.js](file://src/constants/config.js)
- [HomeScreen.js](file://src/screens/HomeScreen.js)

**Section sources**
- [api.js](file://src/services/api.js)
- [config.js](file://src/constants/config.js)

### Storage Keys and History Management
Storage keys are defined centrally and used by the storage service:
- History key stores serialized scan arrays.
- Theme key stores the user’s preferred theme.
- The storage service enforces maximum history length and handles CRUD operations.

Validation and defaults:
- History is limited to a configurable maximum.
- Errors are caught and surfaced with meaningful messages.
- Clearing all data removes all keys in one operation.

**Section sources**
- [config.js](file://src/constants/config.js)
- [storage.js](file://src/services/storage.js)

### Image Processing Configuration
Image processing is driven by configuration:
- Resize dimensions and compression quality are applied during manipulation.
- Thumbnails are generated with smaller dimensions and moderate compression.
- File info extraction determines MIME types based on extensions.

Validation and defaults:
- On failure, the original URI is returned to prevent broken flows.
- Dimensions and formats are validated against configuration values.

**Section sources**
- [imageCompression.js](file://src/utils/imageCompression.js)
- [config.js](file://src/constants/config.js)

### UI Components and Theme Integration
UI components consume theme colors and variants:
- Buttons adapt background, borders, and text colors based on variant and theme.
- Theme toggle renders appropriate icons and styling.
- Screens apply background and text colors consistently.

Responsive patterns:
- Components use flexible layouts and spacing tokens.
- Icons and typography scale appropriately across devices.

**Section sources**
- [Button.js](file://src/components/Button.js)
- [ThemeToggle.js](file://src/components/ThemeToggle.js)
- [HomeScreen.js](file://src/screens/HomeScreen.js)
- [HistoryScreen.js](file://src/screens/HistoryScreen.js)
- [colors.js](file://src/constants/colors.js)

## Dependency Analysis
The configuration system exhibits low coupling and high cohesion:
- Constants are imported only where needed, avoiding global mutable state.
- Services encapsulate configuration usage, enabling easy testing and replacement.
- Hooks isolate theme state and persistence concerns.

```mermaid
graph LR
CFG["config.js"] --> API["api.js"]
CFG --> IMG["imageCompression.js"]
CFG --> STG["storage.js"]
CLR["colors.js"] --> UTH["useTheme.js"]
CLR --> BTN["Button.js"]
CLR --> TGL["ThemeToggle.js"]
UTH --> APP["App.js"]
API --> APP
STG --> HIS["HistoryScreen.js"]
IMG --> HOM["HomeScreen.js"]
```

**Diagram sources**
- [config.js](file://src/constants/config.js)
- [colors.js](file://src/constants/colors.js)
- [api.js](file://src/services/api.js)
- [storage.js](file://src/services/storage.js)
- [imageCompression.js](file://src/utils/imageCompression.js)
- [useTheme.js](file://src/hooks/useTheme.js)
- [ThemeToggle.js](file://src/components/ThemeToggle.js)
- [Button.js](file://src/components/Button.js)
- [HomeScreen.js](file://src/screens/HomeScreen.js)
- [HistoryScreen.js](file://src/screens/HistoryScreen.js)
- [App.js](file://App.js)

**Section sources**
- [config.js](file://src/constants/config.js)
- [colors.js](file://src/constants/colors.js)
- [api.js](file://src/services/api.js)
- [storage.js](file://src/services/storage.js)
- [imageCompression.js](file://src/utils/imageCompression.js)
- [useTheme.js](file://src/hooks/useTheme.js)
- [ThemeToggle.js](file://src/components/ThemeToggle.js)
- [Button.js](file://src/components/Button.js)
- [HomeScreen.js](file://src/screens/HomeScreen.js)
- [HistoryScreen.js](file://src/screens/HistoryScreen.js)
- [App.js](file://App.js)

## Performance Considerations
- Centralized configuration reduces repeated computation and improves cache locality.
- Using constants for timeouts and limits prevents magic numbers and improves maintainability.
- Image compression and thumbnail generation are performed off the main thread via native modules, minimizing UI jank.
- Theme switching is lightweight and relies on persisted state to avoid expensive recomputation.

[No sources needed since this section provides general guidance]

## Troubleshooting Guide
Common issues and resolutions:
- API connectivity failures: Verify base URL and network availability; the service normalizes error messages for user feedback.
- Invalid response format: Ensure the backend returns the expected shape; the service validates response fields before resolving.
- Storage errors: Catch and log errors during read/write operations; the storage service returns safe defaults when data is missing.
- Theme not persisting: Confirm AsyncStorage availability and that the theme key is correctly stored and retrieved.
- Image processing failures: On error, the system falls back to the original URI to prevent broken flows.

**Section sources**
- [api.js](file://src/services/api.js)
- [storage.js](file://src/services/storage.js)
- [useTheme.js](file://src/hooks/useTheme.js)
- [imageCompression.js](file://src/utils/imageCompression.js)

## Conclusion
The configuration and constants system provides a clean separation of concerns, enabling predictable behavior across the app. By centralizing configuration, validating responses, and persisting user preferences, the system remains maintainable and extensible. The theme system offers a seamless dark/light mode experience, while the API and storage layers remain robust and user-friendly.

[No sources needed since this section summarizes without analyzing specific files]

## Appendices

### Environment-Specific Settings
- Build-time metadata is defined in the manifest, including app name, slug, version, permissions, and plugin configurations.
- Dependencies and scripts are declared in the package manifest.

Considerations:
- Keep environment-specific overrides minimal and documented.
- Use constants for shared values to avoid duplication across environments.

**Section sources**
- [app.json](file://app.json)
- [package.json](file://package.json)

### Internationalization and Localization
- The app currently uses hardcoded English strings in UI components and manifests.
- For localization, introduce resource bundles and locale-aware components, and ensure configuration values (e.g., app name/version) are localized where applicable.

[No sources needed since this section provides general guidance]