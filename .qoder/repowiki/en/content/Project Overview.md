# Project Overview

<cite>
**Referenced Files in This Document**
- [README.md](file://README.md)
- [package.json](file://package.json)
- [App.js](file://App.js)
- [src/screens/HomeScreen.js](file://src/screens/HomeScreen.js)
- [src/screens/ResultScreen.js](file://src/screens/ResultScreen.js)
- [src/screens/HistoryScreen.js](file://src/screens/HistoryScreen.js)
- [src/services/api.js](file://src/services/api.js)
- [src/services/storage.js](file://src/services/storage.js)
- [src/hooks/useTheme.js](file://src/hooks/useTheme.js)
- [src/hooks/useImagePicker.js](file://src/hooks/useImagePicker.js)
- [src/utils/imageCompression.js](file://src/utils/imageCompression.js)
- [src/constants/config.js](file://src/constants/config.js)
- [src/components/ThemeToggle.js](file://src/components/ThemeToggle.js)
- [src/components/ResultCard.js](file://src/components/ResultCard.js)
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
StegDetect is a cross-platform mobile application built with React Native and Expo that detects hidden information in images using AI-powered machine learning. The app enables users to upload images from their device’s gallery or capture new photos via the camera, send them to a backend AI service for analysis, and receive clear results indicating whether the image contains hidden data (steganography) along with a confidence score. It also maintains a local history of past scans, supports dark/light theme toggling, and provides sharing capabilities for results.

Key benefits:
- Non-technical users can easily analyze images for hidden content.
- AI-driven predictions with confidence scoring help assess reliability.
- Local history management preserves previous scans for review.
- Cross-platform availability via Expo for Android and iOS.

Core value proposition:
- Empowers users to quickly and confidently evaluate images for potential steganographic content using modern AI, while maintaining privacy and local data control.

Target audience:
- Privacy-conscious individuals, security professionals, researchers, and educators who need a fast, accessible tool to detect hidden data in images.

## Project Structure
The project follows a modular React Native architecture organized by feature areas:
- Entry point and navigation: App.js sets up the native stack navigator and theme provider.
- Screens: HomeScreen, ImagePreviewScreen, ResultScreen, HistoryScreen manage distinct user workflows.
- Services: api.js handles backend communication; storage.js manages local persistence.
- Hooks: useTheme.js and useImagePicker.js encapsulate reusable logic for theme and image selection.
- Utilities: imageCompression.js provides image manipulation helpers.
- Constants: config.js centralizes configuration for API endpoints, image settings, and app metadata.
- Components: reusable UI elements like ThemeToggle and ResultCard.

```mermaid
graph TB
App["App.js<br/>Navigation Container"] --> Home["HomeScreen.js<br/>Main entry"]
App --> Preview["ImagePreviewScreen.js<br/>Image selection"]
App --> Result["ResultScreen.js<br/>Analysis results"]
App --> History["HistoryScreen.js<br/>Scan history"]
Home --> ThemeHook["useTheme.js<br/>Theme management"]
Home --> ImagePickerHook["useImagePicker.js<br/>Gallery/Camera"]
Preview --> ImagePickerHook
Result --> ResultCard["ResultCard.js<br/>Confidence display"]
History --> Storage["storage.js<br/>Local history"]
Home --> API["api.js<br/>Backend integration"]
Preview --> API
Result --> API
API --> Config["config.js<br/>API endpoints & timeouts"]
API --> ImageUtils["imageCompression.js<br/>Compression & metadata"]
```

**Diagram sources**
- [App.js:1-102](file://App.js#L1-L102)
- [src/screens/HomeScreen.js:1-244](file://src/screens/HomeScreen.js#L1-L244)
- [src/screens/ResultScreen.js:1-197](file://src/screens/ResultScreen.js#L1-L197)
- [src/screens/HistoryScreen.js:1-257](file://src/screens/HistoryScreen.js#L1-L257)
- [src/services/api.js:1-116](file://src/services/api.js#L1-L116)
- [src/services/storage.js:1-161](file://src/services/storage.js#L1-L161)
- [src/hooks/useTheme.js:1-79](file://src/hooks/useTheme.js#L1-L79)
- [src/hooks/useImagePicker.js:1-160](file://src/hooks/useImagePicker.js#L1-L160)
- [src/utils/imageCompression.js:1-136](file://src/utils/imageCompression.js#L1-L136)
- [src/constants/config.js:1-62](file://src/constants/config.js#L1-L62)
- [src/components/ResultCard.js:1-169](file://src/components/ResultCard.js#L1-L169)

**Section sources**
- [README.md:25-56](file://README.md#L25-L56)
- [package.json:1-33](file://package.json#L1-L33)

## Core Components
- Navigation and entry point: App.js configures the native stack navigator, theme provider, and integrates hooks for image selection and theme management.
- Home screen: Provides image upload options, theme toggle, and feature highlights.
- Result screen: Displays prediction outcome, confidence score with a progress bar, analyzed image preview, and explanatory text.
- History screen: Lists previous scans with thumbnails, results, confidence, timestamps, pull-to-refresh, and clear-all functionality.
- API service: Encapsulates Axios client configuration, request/response interceptors, and the analyzeImage function for AI predictions.
- Storage service: Manages AsyncStorage-backed history and theme preferences with CRUD operations.
- Theme hook: Handles automatic system preference detection, manual toggling, and persistent theme storage.
- Image picker hook: Centralizes camera and gallery permissions, selection logic, and loading states.
- Image compression utilities: Resize, compress, and format images for efficient uploads and thumbnail generation.
- Constants: Centralized configuration for API endpoints, timeouts, image processing, and app metadata.

**Section sources**
- [App.js:19-101](file://App.js#L19-L101)
- [src/screens/HomeScreen.js:13-140](file://src/screens/HomeScreen.js#L13-L140)
- [src/screens/ResultScreen.js:15-137](file://src/screens/ResultScreen.js#L15-L137)
- [src/screens/HistoryScreen.js:16-200](file://src/screens/HistoryScreen.js#L16-L200)
- [src/services/api.js:50-116](file://src/services/api.js#L50-L116)
- [src/services/storage.js:4-161](file://src/services/storage.js#L4-L161)
- [src/hooks/useTheme.js:16-79](file://src/hooks/useTheme.js#L16-L79)
- [src/hooks/useImagePicker.js:16-160](file://src/hooks/useImagePicker.js#L16-L160)
- [src/utils/imageCompression.js:9-136](file://src/utils/imageCompression.js#L9-L136)
- [src/constants/config.js:4-62](file://src/constants/config.js#L4-L62)

## Architecture Overview
The app follows a layered architecture:
- Presentation layer: Screens and components render UI and collect user actions.
- Domain layer: Hooks encapsulate business logic for theme and image selection.
- Service layer: API client handles network requests and error handling; storage service manages local persistence.
- Utility layer: Image manipulation utilities prepare images for upload and history display.
- Configuration layer: Centralized constants define endpoints, timeouts, and limits.

```mermaid
graph TB
subgraph "Presentation Layer"
HS["HomeScreen.js"]
RS["ResultScreen.js"]
HIS["HistoryScreen.js"]
RC["ResultCard.js"]
TT["ThemeToggle.js"]
end
subgraph "Domain Layer"
UTH["useTheme.js"]
UIP["useImagePicker.js"]
end
subgraph "Service Layer"
API["api.js"]
ST["storage.js"]
end
subgraph "Utility Layer"
IC["imageCompression.js"]
end
subgraph "Configuration Layer"
CFG["config.js"]
end
HS --> UTH
HS --> UIP
RS --> RC
HIS --> ST
HS --> API
RS --> API
API --> IC
API --> CFG
ST --> CFG
UTH --> ST
TT --> UTH
```

**Diagram sources**
- [src/screens/HomeScreen.js:1-244](file://src/screens/HomeScreen.js#L1-L244)
- [src/screens/ResultScreen.js:1-197](file://src/screens/ResultScreen.js#L1-L197)
- [src/screens/HistoryScreen.js:1-257](file://src/screens/HistoryScreen.js#L1-L257)
- [src/components/ResultCard.js:1-169](file://src/components/ResultCard.js#L1-L169)
- [src/components/ThemeToggle.js:1-55](file://src/components/ThemeToggle.js#L1-L55)
- [src/hooks/useTheme.js:1-79](file://src/hooks/useTheme.js#L1-L79)
- [src/hooks/useImagePicker.js:1-160](file://src/hooks/useImagePicker.js#L1-L160)
- [src/services/api.js:1-116](file://src/services/api.js#L1-L116)
- [src/services/storage.js:1-161](file://src/services/storage.js#L1-L161)
- [src/utils/imageCompression.js:1-136](file://src/utils/imageCompression.js#L1-L136)
- [src/constants/config.js:1-62](file://src/constants/config.js#L1-L62)

## Detailed Component Analysis

### Navigation and App Shell
The App component orchestrates navigation, theme, and image selection. It initializes the native stack navigator, applies theme-aware content styles, and wires up hooks for image picker and theme management. On image selection, it navigates to the preview screen.

```mermaid
sequenceDiagram
participant User as "User"
participant App as "App.js"
participant Home as "HomeScreen.js"
participant Picker as "useImagePicker.js"
participant Nav as "NavigationContainer"
User->>Home : "Tap Upload Image"
Home->>Picker : "showImagePickerOptions()"
Picker-->>Home : "Open gallery/camera options"
User->>Picker : "Pick image or take photo"
Picker-->>App : "imageUri"
App->>Nav : "navigate('ImagePreview', { imageUri })"
```

**Diagram sources**
- [App.js:34-45](file://App.js#L34-L45)
- [src/hooks/useImagePicker.js:121-140](file://src/hooks/useImagePicker.js#L121-L140)
- [src/screens/HomeScreen.js:30-36](file://src/screens/HomeScreen.js#L30-L36)

**Section sources**
- [App.js:23-101](file://App.js#L23-L101)

### AI Analysis Workflow
The analysis flow sends an image to the backend AI service and displays results with confidence scoring.

```mermaid
sequenceDiagram
participant User as "User"
participant Result as "ResultScreen.js"
participant API as "api.js"
participant Utils as "imageCompression.js"
participant Storage as "storage.js"
User->>Result : "View result screen"
Result->>API : "analyzeImage(imageUri)"
API->>Utils : "getFileInfo(imageUri)"
Utils-->>API : "{ uri, name, type }"
API->>API : "POST /predict (multipart/form-data)"
API-->>Result : "{ prediction, confidence }"
Result->>Storage : "saveScan({ prediction, confidence, ... })"
Result-->>User : "Show ResultCard with confidence"
```

**Diagram sources**
- [src/screens/ResultScreen.js:23-137](file://src/screens/ResultScreen.js#L23-L137)
- [src/services/api.js:55-88](file://src/services/api.js#L55-L88)
- [src/utils/imageCompression.js:93-120](file://src/utils/imageCompression.js#L93-L120)
- [src/services/storage.js:15-39](file://src/services/storage.js#L15-L39)

**Section sources**
- [src/services/api.js:50-116](file://src/services/api.js#L50-L116)
- [src/utils/imageCompression.js:9-63](file://src/utils/imageCompression.js#L9-L63)
- [src/services/storage.js:15-39](file://src/services/storage.js#L15-L39)

### Result Display and Confidence Scoring
The ResultCard component renders the prediction outcome, confidence percentage, and a progress bar with contextual interpretation.

```mermaid
flowchart TD
Start(["Render ResultCard"]) --> Check["Check prediction text"]
Check --> IsStego{"Is 'Stego' detected?"}
IsStego --> |Yes| StegoColors["Set danger colors"]
IsStego --> |No| NormalColors["Set success colors"]
StegoColors --> Confidence["Format confidence %"]
NormalColors --> Confidence
Confidence --> ProgressBar["Render progress bar width"]
ProgressBar --> Description["Add confidence description"]
Description --> End(["Complete"])
```

**Diagram sources**
- [src/components/ResultCard.js:16-98](file://src/components/ResultCard.js#L16-L98)

**Section sources**
- [src/components/ResultCard.js:16-98](file://src/components/ResultCard.js#L16-L98)

### Theme Management
The useTheme hook loads saved or system theme preferences, exposes toggle and set functions, and persists changes to storage. The ThemeToggle component provides a themed button to switch modes.

```mermaid
sequenceDiagram
participant User as "User"
participant TT as "ThemeToggle.js"
participant Hook as "useTheme.js"
participant Storage as "storage.js"
User->>TT : "Tap theme toggle"
TT->>Hook : "toggleTheme()"
Hook->>Hook : "setTheme(newTheme)"
Hook->>Storage : "saveTheme(theme)"
Hook-->>TT : "isDark, colors"
TT-->>User : "Updated UI theme"
```

**Diagram sources**
- [src/components/ThemeToggle.js:17-33](file://src/components/ThemeToggle.js#L17-L33)
- [src/hooks/useTheme.js:47-60](file://src/hooks/useTheme.js#L47-L60)
- [src/services/storage.js:125-145](file://src/services/storage.js#L125-L145)

**Section sources**
- [src/hooks/useTheme.js:16-79](file://src/hooks/useTheme.js#L16-L79)
- [src/components/ThemeToggle.js:17-33](file://src/components/ThemeToggle.js#L17-L33)
- [src/services/storage.js:125-145](file://src/services/storage.js#L125-L145)

### History Management
The HistoryScreen lists previous scans, supports refresh, individual deletion, and bulk clearing. It uses AsyncStorage for persistence and provides empty-state guidance.

```mermaid
flowchart TD
Load["Load scans on focus"] --> Render["Render list or empty state"]
Render --> Refresh["Pull to refresh"]
Refresh --> Load
Render --> Delete["Delete scan prompt"]
Delete --> ConfirmDelete{"Confirm?"}
ConfirmDelete --> |Yes| Remove["deleteScan(id)"]
ConfirmDelete --> |No| Cancel["Cancel"]
Remove --> Reload["Re-fetch scans"]
Reload --> Render
Render --> Clear["Clear all history prompt"]
Clear --> ConfirmClear{"Confirm?"}
ConfirmClear --> |Yes| Reset["clearHistory()"]
ConfirmClear --> |No| Cancel
Reset --> Render
```

**Diagram sources**
- [src/screens/HistoryScreen.js:28-115](file://src/screens/HistoryScreen.js#L28-L115)
- [src/services/storage.js:45-104](file://src/services/storage.js#L45-L104)

**Section sources**
- [src/screens/HistoryScreen.js:16-200](file://src/screens/HistoryScreen.js#L16-L200)
- [src/services/storage.js:45-104](file://src/services/storage.js#L45-L104)

### Image Selection and Permissions
The useImagePicker hook centralizes camera and gallery permissions, launches the appropriate picker, and manages loading states. It ensures required permissions are granted before proceeding.

```mermaid
flowchart TD
Start(["Open image picker options"]) --> CheckCam["Request camera permission"]
CheckCam --> CamGranted{"Permission granted?"}
CamGranted --> |Yes| LaunchCam["launchCameraAsync"]
CamGranted --> |No| ShowAlertCam["Show permission alert"]
LaunchCam --> CamResult{"Not canceled?"}
CamResult --> |Yes| SetUri["Set imageUri"]
CamResult --> |No| End
Start --> CheckLib["Request media library permission"]
CheckLib --> LibGranted{"Permission granted?"}
LibGranted --> |Yes| LaunchLib["launchImageLibraryAsync"]
LibGranted --> |No| ShowAlertLib["Show permission alert"]
LaunchLib --> LibResult{"Not canceled?"}
LibResult --> |Yes| SetUri
LibResult --> |No| End
SetUri --> End(["Done"])
```

**Diagram sources**
- [src/hooks/useImagePicker.js:23-140](file://src/hooks/useImagePicker.js#L23-L140)

**Section sources**
- [src/hooks/useImagePicker.js:16-160](file://src/hooks/useImagePicker.js#L16-L160)

### Technology Stack
- React Native with Expo for cross-platform mobile development.
- React Navigation for native stack navigation.
- Axios for HTTP requests to the AI backend.
- AsyncStorage for local history and theme persistence.
- Expo Image Picker and Camera for media selection and capture.
- Expo Image Manipulator for compression and thumbnail generation.
- Expo Sharing for result export.

**Section sources**
- [README.md:15-24](file://README.md#L15-L24)
- [package.json:11-27](file://package.json#L11-L27)

## Dependency Analysis
The app exhibits clear separation of concerns:
- App.js depends on navigation, hooks, and screens.
- Screens depend on components, hooks, and services.
- Services depend on constants and utilities.
- Hooks depend on Expo APIs and storage service.
- Utilities depend on Expo Image Manipulator and constants.

```mermaid
graph LR
App["App.js"] --> Nav["@react-navigation/native"]
App --> Stack["@react-navigation/native-stack"]
App --> Screens["Screens/*"]
Screens --> Components["Components/*"]
Screens --> Services["Services/*"]
Services --> Axios["axios"]
Services --> Storage["@react-native-async-storage/async-storage"]
Services --> Utils["Utils/*"]
Hooks["Hooks/*"] --> Expo["Expo Modules"]
Hooks --> Storage
Utils --> ExpoImg["expo-image-manipulator"]
Components --> Expo["Expo UI"]
```

**Diagram sources**
- [App.js:1-102](file://App.js#L1-L102)
- [package.json:11-27](file://package.json#L11-L27)

**Section sources**
- [package.json:11-27](file://package.json#L11-L27)

## Performance Considerations
- Image compression: Resize and compress images before upload to reduce payload size and improve network performance.
- Local caching: Use AsyncStorage for lightweight history and theme data to minimize network calls.
- Lazy loading: Utilize FlatList in HistoryScreen for efficient rendering of long histories.
- Timeout configuration: Configure API timeouts to prevent hanging requests.
- Permission checks: Request permissions proactively to avoid runtime delays during image selection.

[No sources needed since this section provides general guidance]

## Troubleshooting Guide
Common issues and resolutions:
- Metro bundler problems: Clear caches and reset Metro as documented.
- iOS build issues: Install CocoaPods dependencies for iOS builds.
- API connectivity: Ensure the backend is reachable, BASE_URL is configured correctly, and devices are on the same network.
- Permission errors: Enable camera and photo library permissions in device settings.

**Section sources**
- [README.md:219-240](file://README.md#L219-L240)

## Conclusion
StegDetect delivers a streamlined, cross-platform solution for detecting hidden information in images using AI. Its modular architecture, robust theme and history management, and clear user workflows make it accessible to both technical and non-technical users. By leveraging Expo and React Native, it achieves broad compatibility while maintaining a responsive and intuitive interface.

[No sources needed since this section summarizes without analyzing specific files]