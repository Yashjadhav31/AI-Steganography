# Deployment and Distribution

<cite>
**Referenced Files in This Document**
- [package.json](file://package.json)
- [app.json](file://app.json)
- [babel.config.js](file://babel.config.js)
- [App.js](file://App.js)
- [README.md](file://README.md)
- [src/constants/config.js](file://src/constants/config.js)
- [src/services/api.js](file://src/services/api.js)
- [src/services/storage.js](file://src/services/storage.js)
- [src/utils/imageCompression.js](file://src/utils/imageCompression.js)
- [src/hooks/useImagePicker.js](file://src/hooks/useImagePicker.js)
- [src/hooks/useTheme.js](file://src/hooks/useTheme.js)
- [src/screens/HomeScreen.js](file://src/screens/HomeScreen.js)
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
This document provides comprehensive deployment and distribution guidance for the AI Steganography Detection App built with Expo. It covers the Expo build process for iOS, Android, and web, build configuration, asset optimization, distribution channels, store submission requirements, development workflow, testing, release management, CI/CD setup, versioning, updates, rollbacks, and troubleshooting.

## Project Structure
The project is an Expo-managed React Native application with a clear separation of concerns:
- Entry point and navigation are defined in the main App component.
- Platform-specific configuration is centralized in the Expo manifest.
- Services encapsulate API communication and local storage.
- Utilities handle image compression and metadata extraction.
- Hooks manage cross-cutting concerns like theme and image selection.
- Screens implement UI flows for home, preview, results, and history.

```mermaid
graph TB
A["App.js<br/>Navigation and Theme"] --> B["src/screens/HomeScreen.js"]
A --> C["src/screens/ImagePreviewScreen.js"]
A --> D["src/screens/ResultScreen.js"]
A --> E["src/screens/HistoryScreen.js"]
B --> F["src/hooks/useImagePicker.js"]
B --> G["src/hooks/useTheme.js"]
D --> H["src/services/api.js"]
D --> I["src/utils/imageCompression.js"]
E --> J["src/services/storage.js"]
H --> K["src/constants/config.js"]
I --> K
J --> K
```

**Diagram sources**
- [App.js:1-102](file://App.js#L1-L102)
- [src/screens/HomeScreen.js:1-244](file://src/screens/HomeScreen.js#L1-L244)
- [src/hooks/useImagePicker.js:1-160](file://src/hooks/useImagePicker.js#L1-L160)
- [src/hooks/useTheme.js:1-79](file://src/hooks/useTheme.js#L1-L79)
- [src/services/api.js:1-116](file://src/services/api.js#L1-L116)
- [src/utils/imageCompression.js:1-136](file://src/utils/imageCompression.js#L1-L136)
- [src/services/storage.js:1-161](file://src/services/storage.js#L1-L161)
- [src/constants/config.js:1-62](file://src/constants/config.js#L1-L62)

**Section sources**
- [package.json:1-33](file://package.json#L1-L33)
- [app.json:1-61](file://app.json#L1-L61)
- [App.js:1-102](file://App.js#L1-L102)

## Core Components
- Expo configuration (app.json): Defines app metadata, platform-specific settings, permissions, plugins, and asset bundle patterns.
- Build scripts (package.json): Provides commands for development and platform runs.
- Babel configuration (babel.config.js): Standard Expo preset for transpilation.
- API service (src/services/api.js): Centralized HTTP client with interceptors, request validation, and error handling.
- Storage service (src/services/storage.js): AsyncStorage wrapper for scan history and theme preferences.
- Image compression utilities (src/utils/imageCompression.js): Resize, compress, and thumbnail generation with fallbacks.
- Hooks (src/hooks/useImagePicker.js, src/hooks/useTheme.js): Encapsulate permission flows and theme management.
- Screens (src/screens/HomeScreen.js): Present UI and integrate with hooks and services.

**Section sources**
- [app.json:1-61](file://app.json#L1-L61)
- [package.json:5-10](file://package.json#L5-L10)
- [babel.config.js:1-7](file://babel.config.js#L1-L7)
- [src/services/api.js:1-116](file://src/services/api.js#L1-L116)
- [src/services/storage.js:1-161](file://src/services/storage.js#L1-L161)
- [src/utils/imageCompression.js:1-136](file://src/utils/imageCompression.js#L1-L136)
- [src/hooks/useImagePicker.js:1-160](file://src/hooks/useImagePicker.js#L1-L160)
- [src/hooks/useTheme.js:1-79](file://src/hooks/useTheme.js#L1-L79)
- [src/screens/HomeScreen.js:1-244](file://src/screens/HomeScreen.js#L1-L244)

## Architecture Overview
The app follows a layered architecture:
- Presentation layer: Screens and components.
- Domain layer: Hooks for permissions and theme.
- Service layer: API client and storage abstraction.
- Utility layer: Image manipulation and configuration.

```mermaid
graph TB
subgraph "Presentation"
HS["HomeScreen"]
RS["ResultScreen"]
HIS["HistoryScreen"]
end
subgraph "Domain"
UIP["useImagePicker"]
UT["useTheme"]
end
subgraph "Service"
API["api.js"]
ST["storage.js"]
end
subgraph "Utility"
IC["imageCompression.js"]
CFG["config.js"]
end
HS --> UIP
HS --> UT
RS --> API
RS --> IC
HIS --> ST
API --> CFG
IC --> CFG
ST --> CFG
```

**Diagram sources**
- [src/screens/HomeScreen.js:1-244](file://src/screens/HomeScreen.js#L1-L244)
- [src/hooks/useImagePicker.js:1-160](file://src/hooks/useImagePicker.js#L1-L160)
- [src/hooks/useTheme.js:1-79](file://src/hooks/useTheme.js#L1-L79)
- [src/services/api.js:1-116](file://src/services/api.js#L1-L116)
- [src/services/storage.js:1-161](file://src/services/storage.js#L1-L161)
- [src/utils/imageCompression.js:1-136](file://src/utils/imageCompression.js#L1-L136)
- [src/constants/config.js:1-62](file://src/constants/config.js#L1-L62)

## Detailed Component Analysis

### Build and Distribution Pipeline
- Expo Dev Client and EAS Build are recommended for production builds.
- iOS and Android builds require platform-specific credentials and provisioning profiles.
- Web builds are supported via Expo Web target.

```mermaid
sequenceDiagram
participant Dev as "Developer"
participant EAS as "EAS Build"
participant Apple as "Apple App Store Connect"
participant Google as "Google Play Console"
Dev->>EAS : "Submit build job (iOS/Android)"
EAS-->>Dev : "Build logs and artifacts"
Dev->>Apple : "Upload iOS binary (after credentials configured)"
Dev->>Google : "Upload Android app bundle (after keystore configured)"
Apple-->>Dev : "Review and approval"
Google-->>Dev : "Review and approval"
Dev-->>Dev : "Promote to production track"
```

**Diagram sources**
- [README.md:241-259](file://README.md#L241-L259)

**Section sources**
- [README.md:241-259](file://README.md#L241-L259)

### API Workflow for Image Analysis
```mermaid
sequenceDiagram
participant UI as "ResultScreen"
participant API as "api.js"
participant IMG as "imageCompression.js"
participant CFG as "config.js"
UI->>IMG : "compressImage(imageUri)"
IMG-->>UI : "compressedUri"
UI->>API : "analyzeImage(compressedUri)"
API->>CFG : "read API endpoints and timeouts"
API->>API : "construct multipart/form-data"
API-->>UI : "{prediction, confidence}"
UI-->>UI : "render result and share options"
```

**Diagram sources**
- [src/services/api.js:55-88](file://src/services/api.js#L55-L88)
- [src/utils/imageCompression.js:9-33](file://src/utils/imageCompression.js#L9-L33)
- [src/constants/config.js:4-20](file://src/constants/config.js#L4-L20)

**Section sources**
- [src/services/api.js:1-116](file://src/services/api.js#L1-L116)
- [src/utils/imageCompression.js:1-136](file://src/utils/imageCompression.js#L1-L136)
- [src/constants/config.js:1-62](file://src/constants/config.js#L1-L62)

### Image Selection and Permission Flow
```mermaid
flowchart TD
Start(["Open HomeScreen"]) --> Prompt["Show image picker options"]
Prompt --> Choice{"User chooses"}
Choice --> |Take Photo| CamPerm["Request camera permission"]
Choice --> |Gallery| LibPerm["Request media library permission"]
CamPerm --> CamGranted{"Permission granted?"}
LibPerm --> LibGranted{"Permission granted?"}
CamGranted --> |No| AlertCam["Alert user to enable permission"]
CamGranted --> |Yes| LaunchCam["Launch camera"]
LibGranted --> |No| AlertLib["Alert user to enable permission"]
LibGranted --> |Yes| LaunchLib["Launch image library"]
LaunchCam --> GotPhoto{"Captured?"}
LaunchLib --> GotImage{"Selected?"}
GotPhoto --> |Yes| SetUri["Set image URI"]
GotImage --> |Yes| SetUri
GotPhoto --> |No| End
GotImage --> |No| End
SetUri --> End(["Navigate to preview"])
AlertCam --> End
AlertLib --> End
```

**Diagram sources**
- [src/screens/HomeScreen.js:30-36](file://src/screens/HomeScreen.js#L30-L36)
- [src/hooks/useImagePicker.js:23-50](file://src/hooks/useImagePicker.js#L23-L50)
- [src/hooks/useImagePicker.js:55-83](file://src/hooks/useImagePicker.js#L55-L83)
- [src/hooks/useImagePicker.js:88-116](file://src/hooks/useImagePicker.js#L88-L116)

**Section sources**
- [src/hooks/useImagePicker.js:1-160](file://src/hooks/useImagePicker.js#L1-L160)
- [src/screens/HomeScreen.js:1-244](file://src/screens/HomeScreen.js#L1-L244)

### Theme Management and Persistence
```mermaid
flowchart TD
Init(["App start"]) --> LoadSaved["Load saved theme from storage"]
LoadSaved --> HasSaved{"Saved theme exists?"}
HasSaved --> |Yes| ApplySaved["Apply saved theme"]
HasSaved --> |No| SysPref["Use system color scheme"]
ApplySaved --> ComputeColors["Compute theme colors"]
SysPref --> ComputeColors
ComputeColors --> UI["Render UI with theme"]
UI --> Toggle{"User toggles theme?"}
Toggle --> |Yes| Persist["Save new theme to storage"]
Persist --> ComputeColors
Toggle --> |No| End(["Idle"])
```

**Diagram sources**
- [src/hooks/useTheme.js:25-44](file://src/hooks/useTheme.js#L25-L44)
- [src/services/storage.js:125-145](file://src/services/storage.js#L125-L145)

**Section sources**
- [src/hooks/useTheme.js:1-79](file://src/hooks/useTheme.js#L1-L79)
- [src/services/storage.js:1-161](file://src/services/storage.js#L1-L161)

## Dependency Analysis
- Expo SDK and platform plugins define runtime capabilities and permissions.
- Navigation and UI libraries provide routing and theming.
- HTTP client and storage libraries encapsulate external integrations.
- Image manipulation library optimizes assets for upload.

```mermaid
graph LR
Pkg["package.json"] --> Expo["expo"]
Pkg --> RN["react-native"]
Pkg --> RNLibs["@react-navigation/*"]
Pkg --> AX["axios"]
Pkg --> Plugins["expo-* plugins"]
AppJSON["app.json"] --> Expo
AppJSON --> Plugins
AppJSON --> Assets["icons, splash, favicon"]
SrcCfg["src/constants/config.js"] --> API["API endpoints"]
SrcCfg --> IMG["Image compression params"]
SrcCfg --> APP["App settings"]
APIsvc["src/services/api.js"] --> AX
APIsvc --> SrcCfg
ImgUtil["src/utils/imageCompression.js"] --> SrcCfg
StorageSvc["src/services/storage.js"] --> SrcCfg
```

**Diagram sources**
- [package.json:11-27](file://package.json#L11-L27)
- [app.json:2-58](file://app.json#L2-L58)
- [src/constants/config.js:1-62](file://src/constants/config.js#L1-L62)
- [src/services/api.js:1-12](file://src/services/api.js#L1-L12)
- [src/utils/imageCompression.js:1-3](file://src/utils/imageCompression.js#L1-L3)
- [src/services/storage.js:1-2](file://src/services/storage.js#L1-L2)

**Section sources**
- [package.json:1-33](file://package.json#L1-L33)
- [app.json:1-61](file://app.json#L1-L61)
- [src/constants/config.js:1-62](file://src/constants/config.js#L1-L62)

## Performance Considerations
- Image compression reduces payload size and improves upload speed. Tune quality and dimensions in configuration.
- Asset bundle patterns should include only necessary assets to minimize download size.
- Network timeouts and retry logic should be considered at the API client level.
- Local storage limits should be respected to avoid performance degradation.

[No sources needed since this section provides general guidance]

## Troubleshooting Guide
Common build and distribution issues:
- Metro bundler or cache issues: Clear cache and reset Metro.
- iOS build issues: Install pods and ensure proper provisioning profiles.
- API connectivity: Verify backend URL and network access; use device IP for physical devices.
- Permissions denied: Confirm camera and media library permissions are granted.

**Section sources**
- [README.md:221-239](file://README.md#L221-L239)

## Conclusion
The AI Steganography Detection App leverages Expo for efficient cross-platform development and distribution. By following the outlined build, configuration, testing, and release strategies, teams can reliably deliver updates across iOS, Android, and web while maintaining a consistent user experience.

[No sources needed since this section summarizes without analyzing specific files]

## Appendices

### Build Commands and Scripts
- Development and platform runs are defined in package.json scripts.
- Production builds are recommended via EAS Build per project README.

**Section sources**
- [package.json:5-10](file://package.json#L5-L10)
- [README.md:253-259](file://README.md#L253-L259)

### Expo Configuration Checklist
- App metadata and version alignment across app.json and constants.
- Platform-specific permissions and plugin configurations.
- Asset bundle patterns and icon/splash/favicon assets.

**Section sources**
- [app.json:2-58](file://app.json#L2-L58)
- [src/constants/config.js:52-54](file://src/constants/config.js#L52-L54)

### API and Storage Configuration
- API base URL, endpoints, and timeouts.
- Storage keys and history limits.
- Image compression parameters and output formats.

**Section sources**
- [src/constants/config.js:4-20](file://src/constants/config.js#L4-L20)
- [src/constants/config.js:38-47](file://src/constants/config.js#L38-L47)
- [src/constants/config.js:22-36](file://src/constants/config.js#L22-L36)