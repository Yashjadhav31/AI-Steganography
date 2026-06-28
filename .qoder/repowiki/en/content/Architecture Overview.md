# Architecture Overview

<cite>
**Referenced Files in This Document**
- [App.js](file://App.js)
- [package.json](file://package.json)
- [app.json](file://app.json)
- [HomeScreen.js](file://src/screens/HomeScreen.js)
- [ImagePreviewScreen.js](file://src/screens/ImagePreviewScreen.js)
- [ResultScreen.js](file://src/screens/ResultScreen.js)
- [HistoryScreen.js](file://src/screens/HistoryScreen.js)
- [Button.js](file://src/components/Button.js)
- [useTheme.js](file://src/hooks/useTheme.js)
- [useImagePicker.js](file://src/hooks/useImagePicker.js)
- [api.js](file://src/services/api.js)
- [storage.js](file://src/services/storage.js)
- [imageCompression.js](file://src/utils/imageCompression.js)
- [colors.js](file://src/constants/colors.js)
- [config.js](file://src/constants/config.js)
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
This document describes the architecture of the AI Steganography Detection App built with React Native and Expo. The application follows a component-driven design with clear separation of concerns: screens own view logic and user interactions, while services encapsulate business logic such as API communication, storage, and image processing. The app uses React Navigation for navigation, a Hook Pattern for reusable cross-cutting concerns, and a Service Layer Pattern to keep components thin. Observational patterns are applied via React hooks for state and lifecycle management.

## Project Structure
The project is organized by feature and layer:
- src/components: Reusable UI components (Button, ResultCard, ThemeToggle, etc.)
- src/screens: Presentation screens (Home, ImagePreview, Result, History)
- src/hooks: Custom hooks for cross-cutting concerns (useTheme, useImagePicker)
- src/services: Business logic and integration points (api, storage)
- src/utils: Utility functions (imageCompression)
- src/constants: Configuration and theme definitions (colors, config)

```mermaid
graph TB
subgraph "Presentation Layer"
Home["HomeScreen"]
Preview["ImagePreviewScreen"]
Result["ResultScreen"]
History["HistoryScreen"]
end
subgraph "Components"
Btn["Button"]
end
subgraph "Hooks"
ThemeHook["useTheme"]
ImgPickHook["useImagePicker"]
end
subgraph "Services"
ApiSvc["api.js"]
StorageSvc["storage.js"]
end
subgraph "Utilities"
ImgComp["imageCompression.js"]
end
subgraph "Constants"
Cfg["config.js"]
Colors["colors.js"]
end
App["App.js"] --> Home
App --> Preview
App --> Result
App --> History
Home --> Btn
Preview --> Btn
Result --> Btn
History --> Btn
Home --> ThemeHook
Home --> ImgPickHook
Preview --> ApiSvc
Preview --> StorageSvc
Preview --> ImgComp
Result --> StorageSvc
History --> StorageSvc
ApiSvc --> ImgComp
StorageSvc --> Cfg
ThemeHook --> Colors
```

**Diagram sources**
- [App.js:1-102](file://App.js#L1-L102)
- [HomeScreen.js:1-244](file://src/screens/HomeScreen.js#L1-L244)
- [ImagePreviewScreen.js:1-287](file://src/screens/ImagePreviewScreen.js#L1-L287)
- [ResultScreen.js:1-197](file://src/screens/ResultScreen.js#L1-L197)
- [HistoryScreen.js:1-257](file://src/screens/HistoryScreen.js#L1-L257)
- [Button.js:1-135](file://src/components/Button.js#L1-L135)
- [useTheme.js:1-79](file://src/hooks/useTheme.js#L1-L79)
- [useImagePicker.js:1-160](file://src/hooks/useImagePicker.js#L1-L160)
- [api.js:1-116](file://src/services/api.js#L1-L116)
- [storage.js:1-161](file://src/services/storage.js#L1-L161)
- [imageCompression.js:1-136](file://src/utils/imageCompression.js#L1-L136)
- [colors.js:1-93](file://src/constants/colors.js#L1-L93)
- [config.js:1-62](file://src/constants/config.js#L1-L62)

**Section sources**
- [App.js:1-102](file://App.js#L1-L102)
- [package.json:1-33](file://package.json#L1-L33)
- [app.json:1-61](file://app.json#L1-L61)

## Core Components
- App shell and navigation: Orchestrates navigation, theme, and image picker integration.
- Screens: Encapsulate presentation and user interactions per workflow stage.
- Components: Reusable UI primitives with theme-aware styling.
- Hooks: Encapsulate cross-cutting concerns (theme, image selection).
- Services: Provide API client, storage, and image manipulation utilities.
- Constants: Centralized configuration and theme tokens.

Key responsibilities:
- App: Navigation container, theme provider, global state coordination.
- Screens: View logic, navigation triggers, and data orchestration.
- Components: Presentational logic and theme application.
- Hooks: Stateful logic and platform integrations.
- Services: Business logic and persistence.
- Utilities: Image transformations and metadata helpers.

**Section sources**
- [App.js:23-101](file://App.js#L23-L101)
- [HomeScreen.js:13-140](file://src/screens/HomeScreen.js#L13-L140)
- [Button.js:10-106](file://src/components/Button.js#L10-L106)
- [useTheme.js:16-76](file://src/hooks/useTheme.js#L16-L76)
- [useImagePicker.js:16-157](file://src/hooks/useImagePicker.js#L16-L157)
- [api.js:50-116](file://src/services/api.js#L50-L116)
- [storage.js:15-161](file://src/services/storage.js#L15-L161)
- [imageCompression.js:9-136](file://src/utils/imageCompression.js#L9-L136)
- [colors.js:3-93](file://src/constants/colors.js#L3-L93)
- [config.js:4-62](file://src/constants/config.js#L4-L62)

## Architecture Overview
The app follows a layered MVVM-like pattern:
- Views: Screens own view logic and user interactions.
- ViewModel-like services: Services encapsulate business logic and data preparation.
- Model: Plain data structures persisted via storage service.
- Navigation: React Navigation orchestrates transitions between views.

```mermaid
graph TB
Nav["NavigationContainer<br/>createNativeStackNavigator"] --> Home["HomeScreen"]
Nav --> Preview["ImagePreviewScreen"]
Nav --> Result["ResultScreen"]
Nav --> History["HistoryScreen"]
Home --> Btn["Button"]
Preview --> Btn
Result --> Btn
History --> Btn
Home --> ThemeHook["useTheme"]
Home --> ImgPickHook["useImagePicker"]
Preview --> ApiSvc["api.js"]
Preview --> StorageSvc["storage.js"]
Preview --> ImgComp["imageCompression.js"]
Result --> StorageSvc
History --> StorageSvc
ApiSvc --> ImgComp
StorageSvc --> Cfg["config.js"]
ThemeHook --> Colors["colors.js"]
```

**Diagram sources**
- [App.js:52-98](file://App.js#L52-L98)
- [HomeScreen.js:38-139](file://src/screens/HomeScreen.js#L38-L139)
- [ImagePreviewScreen.js:28-200](file://src/screens/ImagePreviewScreen.js#L28-L200)
- [ResultScreen.js:23-137](file://src/screens/ResultScreen.js#L23-L137)
- [HistoryScreen.js:23-200](file://src/screens/HistoryScreen.js#L23-L200)
- [Button.js:23-106](file://src/components/Button.js#L23-L106)
- [useTheme.js:16-76](file://src/hooks/useTheme.js#L16-L76)
- [useImagePicker.js:16-157](file://src/hooks/useImagePicker.js#L16-L157)
- [api.js:50-116](file://src/services/api.js#L50-L116)
- [storage.js:15-161](file://src/services/storage.js#L15-L161)
- [imageCompression.js:9-136](file://src/utils/imageCompression.js#L9-L136)
- [colors.js:3-93](file://src/constants/colors.js#L3-L93)
- [config.js:4-62](file://src/constants/config.js#L4-L62)

## Detailed Component Analysis

### Navigation and App Shell
- App sets up NavigationContainer and Stack Navigator.
- Provides theme and image picker hooks to screens via props.
- Navigates to ImagePreview when an image is selected.

```mermaid
sequenceDiagram
participant App as "App.js"
participant Nav as "NavigationContainer"
participant Stack as "Stack.Navigator"
participant Home as "HomeScreen"
participant ImgPick as "useImagePicker"
App->>Nav : "Initialize container"
App->>Stack : "Define screens"
Home->>ImgPick : "Show image picker options"
ImgPick-->>App : "imageUri"
App->>Nav : "navigate('ImagePreview', { imageUri })"
```

**Diagram sources**
- [App.js:23-101](file://App.js#L23-L101)
- [useImagePicker.js:121-140](file://src/hooks/useImagePicker.js#L121-L140)

**Section sources**
- [App.js:23-101](file://App.js#L23-L101)

### Home Screen
- Presents upload and history actions.
- Integrates ThemeToggle and Button components.
- Delegates image selection to the shared hook.

```mermaid
flowchart TD
Start(["HomeScreen mounted"]) --> RenderUI["Render header, features, buttons"]
RenderUI --> OnUpload["Button 'Upload Image' pressed"]
OnUpload --> DelegatePick["Delegate to useImagePicker.showImagePickerOptions()"]
DelegatePick --> WaitPick["Await user choice"]
WaitPick --> NavigatePreview["Navigate to ImagePreview with imageUri"]
RenderUI --> OnHistory["Button 'View History' pressed"]
OnHistory --> NavigateHistory["Navigate to History"]
```

**Diagram sources**
- [HomeScreen.js:30-36](file://src/screens/HomeScreen.js#L30-L36)
- [useImagePicker.js:121-140](file://src/hooks/useImagePicker.js#L121-L140)

**Section sources**
- [HomeScreen.js:13-140](file://src/screens/HomeScreen.js#L13-L140)

### Image Preview Screen
- Displays selected image and metadata.
- Compresses image, creates thumbnail, calls API, saves to history, navigates to result.

```mermaid
sequenceDiagram
participant Preview as "ImagePreviewScreen"
participant Comp as "imageCompression.js"
participant API as "api.js"
participant Store as "storage.js"
Preview->>Comp : "compressImage(imageUri)"
Comp-->>Preview : "compressedUri"
Preview->>Comp : "createThumbnail(imageUri)"
Comp-->>Preview : "thumbnailUri"
Preview->>API : "analyzeImage(compressedUri)"
API-->>Preview : "{prediction, confidence}"
Preview->>Store : "saveScan({id, imageUri, thumbnailUri, prediction, confidence, timestamp})"
Store-->>Preview : "ok"
Preview->>Preview : "navigate('Result', {result, imageUri})"
```

**Diagram sources**
- [ImagePreviewScreen.js:53-96](file://src/screens/ImagePreviewScreen.js#L53-L96)
- [imageCompression.js:9-63](file://src/utils/imageCompression.js#L9-L63)
- [api.js:55-88](file://src/services/api.js#L55-L88)
- [storage.js:15-39](file://src/services/storage.js#L15-L39)

**Section sources**
- [ImagePreviewScreen.js:28-200](file://src/screens/ImagePreviewScreen.js#L28-L200)
- [imageCompression.js:9-136](file://src/utils/imageCompression.js#L9-L136)
- [api.js:50-116](file://src/services/api.js#L50-L116)
- [storage.js:15-161](file://src/services/storage.js#L15-L161)

### Result Screen
- Displays analysis outcome, image, and explanation.
- Offers actions to scan another image, view history, or share results.

```mermaid
flowchart TD
Enter(["ResultScreen"]) --> Render["Render result card and image"]
Render --> Actions{"User action"}
Actions --> |Scan Another| GoHome["navigate('Home')"]
Actions --> |View History| GoHistory["navigate('History')"]
Actions --> |Share Result| Share["expo-sharing shareAsync(imageUri)"]
Share --> End(["Done"])
GoHome --> End
GoHistory --> End
```

**Diagram sources**
- [ResultScreen.js:23-137](file://src/screens/ResultScreen.js#L23-L137)

**Section sources**
- [ResultScreen.js:15-197](file://src/screens/ResultScreen.js#L15-L197)

### History Screen
- Lists previous scans, supports refresh, delete individual scans, and clear history.
- Uses focus effect to reload data when screen becomes active.

```mermaid
sequenceDiagram
participant History as "HistoryScreen"
participant Store as "storage.js"
History->>Store : "getScans()"
Store-->>History : "Array of scans"
History->>History : "Render list with controls"
History->>Store : "deleteScan(id) or clearHistory()"
Store-->>History : "ok"
History->>History : "Re-render list"
```

**Diagram sources**
- [HistoryScreen.js:23-200](file://src/screens/HistoryScreen.js#L23-L200)
- [storage.js:45-104](file://src/services/storage.js#L45-L104)

**Section sources**
- [HistoryScreen.js:16-257](file://src/screens/HistoryScreen.js#L16-L257)
- [storage.js:15-161](file://src/services/storage.js#L15-L161)

### Theme Management (Hook Pattern)
- useTheme manages theme state, persists to storage, and exposes theme-aware colors.
- Integrates with system color scheme and provides toggle/set functions.

```mermaid
flowchart TD
Init(["useTheme init"]) --> Load["Load saved theme or use system preference"]
Load --> Expose["Expose {theme, colors, toggleTheme, setTheme, isDark, isLoading}"]
Expose --> Persist["On setTheme: saveTheme(theme)"]
Persist --> Done(["Ready"])
```

**Diagram sources**
- [useTheme.js:16-76](file://src/hooks/useTheme.js#L16-L76)
- [storage.js:125-145](file://src/services/storage.js#L125-L145)
- [colors.js:3-93](file://src/constants/colors.js#L3-L93)

**Section sources**
- [useTheme.js:1-79](file://src/hooks/useTheme.js#L1-L79)
- [colors.js:1-93](file://src/constants/colors.js#L1-L93)
- [storage.js:125-145](file://src/services/storage.js#L125-L145)

### Image Picker (Hook Pattern)
- useImagePicker centralizes permissions, gallery/camera selection, and error handling.
- Returns imageUri to trigger navigation to preview.

```mermaid
flowchart TD
Start(["useImagePicker"]) --> Prompt["Alert: 'Take Photo' vs 'Choose from Gallery' vs 'Cancel'"]
Prompt --> Choice{"User chooses"}
Choice --> |Take Photo| CamPerm["requestCameraPermissionsAsync()"]
CamPerm --> CamLaunch["launchCameraAsync(...)"]
CamLaunch --> GotCam["setImageUri(asset.uri)"]
Choice --> |Choose from Gallery| LibPerm["requestMediaLibraryPermissionsAsync()"]
LibPerm --> LibLaunch["launchImageLibraryAsync(...)"]
LibLaunch --> GotLib["setImageUri(asset.uri)"]
Choice --> |Cancel| End(["Exit"])
GotCam --> End
GotLib --> End
```

**Diagram sources**
- [useImagePicker.js:16-157](file://src/hooks/useImagePicker.js#L16-L157)

**Section sources**
- [useImagePicker.js:1-160](file://src/hooks/useImagePicker.js#L1-L160)

### API Service Layer Pattern
- api.js encapsulates HTTP requests, interceptors, and response validation.
- Provides analyzeImage and testConnection, and updates base URL dynamically.

```mermaid
flowchart TD
Call(["analyzeImage(imageUri)"]) --> GetInfo["getFileInfo(imageUri)"]
GetInfo --> FormData["Create FormData with image"]
FormData --> Post["POST /predict with multipart/form-data"]
Post --> Validate["Validate response shape"]
Validate --> Return["Return {prediction, confidence}"]
Post --> |Error| Handle["Intercept and normalize error"]
Handle --> Throw["Throw Error"]
```

**Diagram sources**
- [api.js:55-88](file://src/services/api.js#L55-L88)
- [imageCompression.js:93-120](file://src/utils/imageCompression.js#L93-L120)

**Section sources**
- [api.js:1-116](file://src/services/api.js#L1-L116)
- [imageCompression.js:9-136](file://src/utils/imageCompression.js#L9-L136)

### Storage Service Layer Pattern
- storage.js abstracts AsyncStorage operations for scan history and theme.
- Enforces limits and provides CRUD operations.

```mermaid
flowchart TD
Save(["saveScan(scanData)"]) --> Load["getScans()"]
Load --> Merge["Prepend new scan, trim to MAX_HISTORY_ITEMS"]
Merge --> Persist["AsyncStorage.setItem(HISTORY, JSON)"]
Persist --> Done(["Saved"])
```

**Diagram sources**
- [storage.js:15-39](file://src/services/storage.js#L15-L39)
- [config.js:46-54](file://src/constants/config.js#L46-L54)

**Section sources**
- [storage.js:1-161](file://src/services/storage.js#L1-L161)
- [config.js:38-62](file://src/constants/config.js#L38-L62)

### Component Composition Patterns
- Screens compose reusable components (Button) and pass theme colors.
- Components are theme-aware and accept colors prop for rendering.

```mermaid
classDiagram
class HomeScreen
class ImagePreviewScreen
class ResultScreen
class HistoryScreen
class Button
class useTheme
class useImagePicker
HomeScreen --> Button : "renders"
ImagePreviewScreen --> Button : "renders"
ResultScreen --> Button : "renders"
HistoryScreen --> Button : "renders"
HomeScreen --> useTheme : "uses"
HomeScreen --> useImagePicker : "uses"
```

**Diagram sources**
- [HomeScreen.js:38-139](file://src/screens/HomeScreen.js#L38-L139)
- [ImagePreviewScreen.js:129-198](file://src/screens/ImagePreviewScreen.js#L129-L198)
- [ResultScreen.js:71-136](file://src/screens/ResultScreen.js#L71-L136)
- [HistoryScreen.js:175-199](file://src/screens/HistoryScreen.js#L175-L199)
- [Button.js:23-106](file://src/components/Button.js#L23-L106)
- [useTheme.js:16-76](file://src/hooks/useTheme.js#L16-L76)
- [useImagePicker.js:16-157](file://src/hooks/useImagePicker.js#L16-L157)

**Section sources**
- [Button.js:10-135](file://src/components/Button.js#L10-L135)

## Dependency Analysis
External dependencies and integration points:
- Navigation: @react-navigation/native, @react-navigation/native-stack
- Platform APIs: expo-image-picker, expo-camera, expo-image-manipulator, expo-sharing
- Networking: axios
- Storage: @react-native-async-storage/async-storage
- UI: react-native, react-native-screens, react-native-safe-area-context

```mermaid
graph LR
App["App.js"] --> Nav["@react-navigation/native + native-stack"]
Home["HomeScreen"] --> Btn["Button"]
Preview["ImagePreviewScreen"] --> ImgPick["expo-image-picker"]
Preview --> ImgManip["expo-image-manipulator"]
Preview --> Api["axios"]
Result["ResultScreen"] --> Sharing["expo-sharing"]
History["HistoryScreen"] --> Storage["@react-native-async-storage/async-storage"]
Api --> Axios["axios"]
Storage --> AsyncStorage["@react-native-async-storage/async-storage"]
```

**Diagram sources**
- [package.json:11-26](file://package.json#L11-L26)
- [ImagePreviewScreen.js:14-16](file://src/screens/ImagePreviewScreen.js#L14-L16)
- [ResultScreen.js:13](file://src/screens/ResultScreen.js#L13)
- [api.js:1](file://src/services/api.js#L1)
- [storage.js:1](file://src/services/storage.js#L1)

**Section sources**
- [package.json:11-26](file://package.json#L11-L26)

## Performance Considerations
- Image compression: Resize and compress images before upload to reduce payload size and improve network throughput.
- Lazy loading: Use FlatList in HistoryScreen to render only visible items.
- Minimize re-renders: Keep screens pure and pass memoized callbacks via props.
- Network timeouts: Configure axios timeout to avoid hanging requests.
- Storage limits: Enforce maximum history items to prevent unbounded growth.

[No sources needed since this section provides general guidance]

## Troubleshooting Guide
Common issues and resolutions:
- Permission errors: Ensure camera and media library permissions are granted; the image picker hook surfaces user-friendly alerts.
- API connectivity: Use testConnection to detect server reachability; interceptors normalize error messages.
- Storage failures: Wrap storage operations in try/catch and log errors; provide fallbacks where appropriate.
- Navigation readiness: Guard navigation calls with navigationRef.isReady() to avoid runtime errors.

**Section sources**
- [useImagePicker.js:23-50](file://src/hooks/useImagePicker.js#L23-L50)
- [api.js:94-105](file://src/services/api.js#L94-L105)
- [storage.js:15-39](file://src/services/storage.js#L15-L39)
- [App.js:34-45](file://App.js#L34-L45)

## Conclusion
The AI Steganography Detection App employs a clean, layered architecture with clear separation of concerns. Screens own view logic, hooks encapsulate cross-cutting concerns, and services provide robust business logic and persistence. React Navigation orchestrates navigation, while reusable components ensure consistent UI and theme application. The design supports scalability, maintainability, and cross-platform deployment via Expo.