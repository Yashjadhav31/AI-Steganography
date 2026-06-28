# State Management

<cite>
**Referenced Files in This Document**
- [App.js](file://App.js)
- [useTheme.js](file://src/hooks/useTheme.js)
- [useImagePicker.js](file://src/hooks/useImagePicker.js)
- [colors.js](file://src/constants/colors.js)
- [storage.js](file://src/services/storage.js)
- [config.js](file://src/constants/config.js)
- [ThemeToggle.js](file://src/components/ThemeToggle.js)
- [HomeScreen.js](file://src/screens/HomeScreen.js)
- [ImagePreviewScreen.js](file://src/screens/ImagePreviewScreen.js)
- [ResultScreen.js](file://src/screens/ResultScreen.js)
- [HistoryScreen.js](file://src/screens/HistoryScreen.js)
- [HistoryItem.js](file://src/components/HistoryItem.js)
- [api.js](file://src/services/api.js)
- [imageCompression.js](file://src/utils/imageCompression.js)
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
This document explains the state management system in the AI Steganography Detection App with a focus on the custom hooks architecture. It covers how useTheme and useImagePicker encapsulate reusable logic for theme switching and image selection, how state is synchronized across components, and how persistence and performance are handled. It also documents hook usage patterns, parameter passing, composition, and testing approaches.

## Project Structure
The app follows a modular structure with clear separation of concerns:
- Hooks live under src/hooks and expose composable stateful logic.
- Screens under src/screens consume hooks and pass derived state to presentational components.
- Services under src/services encapsulate persistence and network logic.
- Constants under src/constants centralize configuration and theme definitions.
- Utilities under src/utils provide image manipulation helpers.

```mermaid
graph TB
subgraph "App Layer"
App["App.js"]
end
subgraph "Hooks"
HookTheme["useTheme.js"]
HookImage["useImagePicker.js"]
end
subgraph "Screens"
Home["HomeScreen.js"]
Preview["ImagePreviewScreen.js"]
Result["ResultScreen.js"]
History["HistoryScreen.js"]
end
subgraph "Components"
ThemeToggle["ThemeToggle.js"]
HistoryItem["HistoryItem.js"]
end
subgraph "Services"
Storage["storage.js"]
API["api.js"]
end
subgraph "Constants"
Colors["colors.js"]
Config["config.js"]
end
Utils["imageCompression.js"]
App --> HookTheme
App --> HookImage
App --> Home
Home --> ThemeToggle
HookImage --> Preview
Preview --> API
Preview --> Storage
Preview --> Utils
Result --> History
History --> Storage
HookTheme --> Colors
HookTheme --> Storage
HookTheme --> App
HookImage --> App
```

**Diagram sources**
- [App.js:1-102](file://App.js#L1-L102)
- [useTheme.js:1-79](file://src/hooks/useTheme.js#L1-L79)
- [useImagePicker.js:1-160](file://src/hooks/useImagePicker.js#L1-L160)
- [HomeScreen.js:1-244](file://src/screens/HomeScreen.js#L1-L244)
- [ImagePreviewScreen.js:1-287](file://src/screens/ImagePreviewScreen.js#L1-L287)
- [ResultScreen.js:1-197](file://src/screens/ResultScreen.js#L1-L197)
- [HistoryScreen.js:1-257](file://src/screens/HistoryScreen.js#L1-L257)
- [ThemeToggle.js:1-55](file://src/components/ThemeToggle.js#L1-L55)
- [HistoryItem.js:1-138](file://src/components/HistoryItem.js#L1-L138)
- [storage.js:1-161](file://src/services/storage.js#L1-L161)
- [api.js:1-116](file://src/services/api.js#L1-L116)
- [colors.js:1-93](file://src/constants/colors.js#L1-L93)
- [config.js:1-62](file://src/constants/config.js#L1-L62)
- [imageCompression.js:1-136](file://src/utils/imageCompression.js#L1-L136)

**Section sources**
- [App.js:1-102](file://App.js#L1-L102)
- [config.js:1-62](file://src/constants/config.js#L1-L62)

## Core Components
- useTheme: Manages theme state (light/dark), persists preferences, and exposes derived colors and toggles.
- useImagePicker: Encapsulates image selection from gallery/camera, permissions, and loading states.
- ThemeToggle: Presentational component consuming theme props.
- Screens: HomeScreen, ImagePreviewScreen, ResultScreen, HistoryScreen integrate hooks and pass props downstream.
- Services: storage.js handles AsyncStorage-based persistence; api.js manages HTTP requests.
- Constants: colors.js defines theme palettes; config.js centralizes keys and limits.

Key responsibilities:
- Hook encapsulation: Both hooks isolate side effects and state updates.
- Prop drilling reduction: Hooks are consumed at the top level and passed down as props.
- Persistence: Theme and scan history are persisted to AsyncStorage.
- Composition: Hooks are composed in App.js and reused across screens.

**Section sources**
- [useTheme.js:1-79](file://src/hooks/useTheme.js#L1-L79)
- [useImagePicker.js:1-160](file://src/hooks/useImagePicker.js#L1-L160)
- [ThemeToggle.js:1-55](file://src/components/ThemeToggle.js#L1-L55)
- [HomeScreen.js:1-244](file://src/screens/HomeScreen.js#L1-L244)
- [HistoryScreen.js:1-257](file://src/screens/HistoryScreen.js#L1-L257)
- [storage.js:1-161](file://src/services/storage.js#L1-L161)
- [colors.js:1-93](file://src/constants/colors.js#L1-L93)
- [config.js:1-62](file://src/constants/config.js#L1-L62)

## Architecture Overview
The state lifecycle flows from hooks to screens and services, with persistence and UI updates coordinated centrally.

```mermaid
sequenceDiagram
participant App as "App.js"
participant ThemeHook as "useTheme"
participant ImageHook as "useImagePicker"
participant Home as "HomeScreen"
participant Preview as "ImagePreviewScreen"
participant API as "api.js"
participant Storage as "storage.js"
App->>ThemeHook : "consume theme state"
App->>ImageHook : "consume image picker state"
App->>Home : "pass colors, isDark, toggleTheme, showImagePicker"
Home->>ThemeHook : "toggleTheme()"
ThemeHook->>Storage : "saveTheme(theme)"
ThemeHook-->>App : "theme, colors, isDark"
Home->>ImageHook : "showImagePickerOptions()"
ImageHook-->>Preview : "imageUri"
Preview->>API : "analyzeImage(imageUri)"
API-->>Preview : "{prediction, confidence}"
Preview->>Storage : "saveScan(scanData)"
Preview-->>App : "navigate('Result')"
```

**Diagram sources**
- [App.js:23-101](file://App.js#L23-L101)
- [useTheme.js:16-76](file://src/hooks/useTheme.js#L16-L76)
- [useImagePicker.js:16-160](file://src/hooks/useImagePicker.js#L16-L160)
- [HomeScreen.js:23-140](file://src/screens/HomeScreen.js#L23-L140)
- [ImagePreviewScreen.js:28-200](file://src/screens/ImagePreviewScreen.js#L28-L200)
- [api.js:55-88](file://src/services/api.js#L55-L88)
- [storage.js:15-39](file://src/services/storage.js#L15-L39)

## Detailed Component Analysis

### useTheme Hook
Purpose:
- Centralizes theme state and persistence.
- Derives theme-aware colors and exposes toggle/set functions.
- Handles system color scheme fallback and loading state.

Implementation highlights:
- Uses useColorScheme for OS-level preference.
- Loads saved theme on mount; falls back to system or light.
- Persists theme changes via saveTheme.
- Exposes isLoading to coordinate UI rendering.

```mermaid
flowchart TD
Start(["Mount useTheme"]) --> LoadSaved["Load saved theme from storage"]
LoadSaved --> HasSaved{"Saved theme exists?"}
HasSaved --> |Yes| ApplySaved["Set theme to saved value"]
HasSaved --> |No| UseSystem["Set theme to systemColorScheme or 'light'"]
ApplySaved --> Persist["Persist theme to storage"]
UseSystem --> Persist
Persist --> Ready["Expose theme, colors, toggle, setTheme, isDark, isLoading"]
```

**Diagram sources**
- [useTheme.js:25-44](file://src/hooks/useTheme.js#L25-L44)
- [useTheme.js:47-60](file://src/hooks/useTheme.js#L47-L60)
- [storage.js:125-145](file://src/services/storage.js#L125-L145)
- [colors.js:3-77](file://src/constants/colors.js#L3-L77)

**Section sources**
- [useTheme.js:16-76](file://src/hooks/useTheme.js#L16-L76)
- [storage.js:125-145](file://src/services/storage.js#L125-L145)
- [colors.js:3-77](file://src/constants/colors.js#L3-L77)

### useImagePicker Hook
Purpose:
- Encapsulates image selection from gallery or camera.
- Handles permissions and error alerts.
- Provides loading state and option presentation.

Implementation highlights:
- Requests camera and media library permissions.
- Uses expo-image-picker to launch camera/gallery.
- Normalizes selection result and clears selection.
- Exposes pickImage, takePhoto, showImagePickerOptions, clearImage, and isLoading.

```mermaid
flowchart TD
Start(["Call showImagePickerOptions"]) --> Alert["Show Alert with options"]
Alert --> Option{"User selects"}
Option --> |Take Photo| RequestCam["requestCameraPermission()"]
Option --> |Choose from Gallery| RequestMedia["requestMediaLibraryPermissionsAsync()"]
RequestCam --> CamGranted{"Permission granted?"}
RequestMedia --> MediaGranted{"Permission granted?"}
CamGranted --> |No| Stop["Stop and show alert"]
MediaGranted --> |No| Stop
CamGranted --> |Yes| LaunchCam["launchCameraAsync()"]
MediaGranted --> |Yes| LaunchLib["launchImageLibraryAsync()"]
LaunchCam --> GotPhoto{"Result not canceled?"}
LaunchLib --> GotPhoto
GotPhoto --> |Yes| SetUri["setImageUri(asset.uri)"]
GotPhoto --> |No| End["End"]
SetUri --> End
Stop --> End
```

**Diagram sources**
- [useImagePicker.js:121-140](file://src/hooks/useImagePicker.js#L121-L140)
- [useImagePicker.js:23-50](file://src/hooks/useImagePicker.js#L23-L50)
- [useImagePicker.js:55-83](file://src/hooks/useImagePicker.js#L55-L83)
- [useImagePicker.js:88-116](file://src/hooks/useImagePicker.js#L88-L116)

**Section sources**
- [useImagePicker.js:16-160](file://src/hooks/useImagePicker.js#L16-L160)

### ThemeToggle Component
Purpose:
- Renders a theme switch button using current theme state.
- Receives colors and onToggle callback from parent.

Integration:
- Consumes isDark and colors from useTheme.
- Calls onToggle from parent props.

**Section sources**
- [ThemeToggle.js:17-33](file://src/components/ThemeToggle.js#L17-L33)

### HomeScreen Integration
Purpose:
- Demonstrates hook consumption and prop forwarding.
- Integrates ThemeToggle and Button components.

Key interactions:
- Passes colors, isDark, toggleTheme, and showImagePicker to children.
- Navigates to History and triggers image picker options.

**Section sources**
- [HomeScreen.js:23-140](file://src/screens/HomeScreen.js#L23-L140)

### ImagePreviewScreen Workflow
Purpose:
- Displays selected image, loads metadata, and triggers analysis.
- Compresses image, creates thumbnail, saves scan, and navigates to Result.

Key steps:
- Loads image dimensions on mount.
- Compresses image and creates thumbnail.
- Calls analyzeImage and persists scan via saveScan.
- Navigates to Result with result and imageUri.

```mermaid
sequenceDiagram
participant Preview as "ImagePreviewScreen"
participant Utils as "imageCompression.js"
participant API as "api.js"
participant Storage as "storage.js"
Preview->>Utils : "compressImage(imageUri)"
Utils-->>Preview : "compressedUri"
Preview->>Utils : "createThumbnail(imageUri)"
Utils-->>Preview : "thumbnailUri"
Preview->>API : "analyzeImage(compressedUri)"
API-->>Preview : "{prediction, confidence}"
Preview->>Storage : "saveScan({id, imageUri, thumbnailUri, prediction, confidence, timestamp})"
Preview-->>Preview : "navigate('Result', {result, imageUri})"
```

**Diagram sources**
- [ImagePreviewScreen.js:53-96](file://src/screens/ImagePreviewScreen.js#L53-L96)
- [imageCompression.js:9-33](file://src/utils/imageCompression.js#L9-L33)
- [imageCompression.js:40-63](file://src/utils/imageCompression.js#L40-L63)
- [api.js:55-88](file://src/services/api.js#L55-L88)
- [storage.js:15-39](file://src/services/storage.js#L15-L39)

**Section sources**
- [ImagePreviewScreen.js:28-200](file://src/screens/ImagePreviewScreen.js#L28-L200)
- [imageCompression.js:1-136](file://src/utils/imageCompression.js#L1-L136)
- [api.js:1-116](file://src/services/api.js#L1-L116)
- [storage.js:1-161](file://src/services/storage.js#L1-L161)

### ResultScreen and HistoryScreen
- ResultScreen displays analysis outcome and provides actions (share, navigate).
- HistoryScreen lists persisted scans, supports refresh, delete, and clear-all operations.

**Section sources**
- [ResultScreen.js:23-137](file://src/screens/ResultScreen.js#L23-L137)
- [HistoryScreen.js:23-200](file://src/screens/HistoryScreen.js#L23-L200)

## Dependency Analysis
- App.js composes both hooks and passes derived props to screens.
- Screens depend on hooks for state and on services for persistence/network.
- Hooks depend on constants for keys and on services for persistence.
- Components depend on colors for theming.

```mermaid
graph LR
App["App.js"] --> ThemeHook["useTheme.js"]
App --> ImageHook["useImagePicker.js"]
ThemeHook --> Colors["colors.js"]
ThemeHook --> Storage["storage.js"]
ImageHook --> Storage
Home["HomeScreen.js"] --> ThemeHook
Home --> ThemeToggle["ThemeToggle.js"]
Preview["ImagePreviewScreen.js"] --> API["api.js"]
Preview --> Storage
Preview --> Utils["imageCompression.js"]
Result["ResultScreen.js"] --> History["HistoryScreen.js"]
History --> Storage
History --> HistoryItem["HistoryItem.js"]
```

**Diagram sources**
- [App.js:23-101](file://App.js#L23-L101)
- [useTheme.js:1-79](file://src/hooks/useTheme.js#L1-L79)
- [useImagePicker.js:1-160](file://src/hooks/useImagePicker.js#L1-L160)
- [colors.js:1-93](file://src/constants/colors.js#L1-L93)
- [storage.js:1-161](file://src/services/storage.js#L1-L161)
- [HomeScreen.js:1-244](file://src/screens/HomeScreen.js#L1-L244)
- [ThemeToggle.js:1-55](file://src/components/ThemeToggle.js#L1-L55)
- [ImagePreviewScreen.js:1-287](file://src/screens/ImagePreviewScreen.js#L1-L287)
- [api.js:1-116](file://src/services/api.js#L1-L116)
- [imageCompression.js:1-136](file://src/utils/imageCompression.js#L1-L136)
- [ResultScreen.js:1-197](file://src/screens/ResultScreen.js#L1-L197)
- [HistoryScreen.js:1-257](file://src/screens/HistoryScreen.js#L1-L257)
- [HistoryItem.js:1-138](file://src/components/HistoryItem.js#L1-L138)

**Section sources**
- [App.js:1-102](file://App.js#L1-L102)
- [config.js:38-42](file://src/constants/config.js#L38-L42)

## Performance Considerations
- Asynchronous persistence: Theme and scan history are persisted asynchronously; loading states prevent premature UI renders.
- Image compression: Pre-upload compression reduces payload size and improves upload speed.
- Memoization: useCallback is used in hooks to prevent unnecessary re-renders of event handlers.
- Lazy loading: HistoryScreen uses useFocusEffect to reload data only when the screen is focused.
- Memory management: Screens manage local state for image info and analysis state; navigation replaces screens to avoid deep stacks.

[No sources needed since this section provides general guidance]

## Troubleshooting Guide
Common issues and resolutions:
- Theme not persisting:
  - Verify AsyncStorage keys and that saveTheme/getTheme are invoked.
  - Check for errors in storage.js and ensure theme fallback logic runs.
- Permission denied for camera/gallery:
  - Confirm requestCameraPermissionsAsync and requestMediaLibraryPermissionsAsync are awaited.
  - Ensure user grants permissions; show contextual alerts.
- Image selection returns canceled:
  - Guard against result.canceled and empty assets arrays.
- API errors:
  - Inspect response interceptors and error messages; handle timeouts and connectivity issues.
- History not updating:
  - Ensure useFocusEffect triggers loadScans and that clearHistory/deleteScan update state.

**Section sources**
- [storage.js:125-145](file://src/services/storage.js#L125-L145)
- [useImagePicker.js:23-50](file://src/hooks/useImagePicker.js#L23-L50)
- [useImagePicker.js:55-83](file://src/hooks/useImagePicker.js#L55-L83)
- [useImagePicker.js:88-116](file://src/hooks/useImagePicker.js#L88-L116)
- [api.js:15-48](file://src/services/api.js#L15-L48)
- [HistoryScreen.js:29-46](file://src/screens/HistoryScreen.js#L29-L46)

## Conclusion
The app’s state management centers on two custom hooks that encapsulate cross-cutting concerns: theme and image selection. They are composed at the top level and passed down as props, minimizing prop drilling while keeping logic centralized. Persistence is handled via AsyncStorage, and performance is improved through compression and memoization. The architecture supports easy testing and future extensibility.