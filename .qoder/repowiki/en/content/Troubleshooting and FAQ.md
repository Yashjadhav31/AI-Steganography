# Troubleshooting and FAQ

<cite>
**Referenced Files in This Document**
- [package.json](file://package.json)
- [app.json](file://app.json)
- [README.md](file://README.md)
- [App.js](file://App.js)
- [src/constants/config.js](file://src/constants/config.js)
- [src/constants/colors.js](file://src/constants/colors.js)
- [src/services/api.js](file://src/services/api.js)
- [src/services/storage.js](file://src/services/storage.js)
- [src/utils/imageCompression.js](file://src/utils/imageCompression.js)
- [src/hooks/useTheme.js](file://src/hooks/useTheme.js)
- [src/hooks/useImagePicker.js](file://src/hooks/useImagePicker.js)
- [src/screens/HomeScreen.js](file://src/screens/HomeScreen.js)
- [src/screens/ResultScreen.js](file://src/screens/ResultScreen.js)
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
9. [FAQ](#faq)
10. [Security, Privacy, and Compliance](#security-privacy-and-compliance)
11. [Conclusion](#conclusion)

## Introduction
This document provides comprehensive troubleshooting and Frequently Asked Questions for the AI Steganography Detection App. It covers development environment issues, API and network connectivity problems, performance optimization, memory management, debugging techniques, user experience pitfalls, diagnostics, and security/privacy considerations. The goal is to help developers and users quickly diagnose and resolve issues while understanding the app’s architecture and behavior.

## Project Structure
The app is a React Native (Expo) project organized around a navigation-driven flow with modular services for API communication, storage, and image manipulation. Key areas include:
- Navigation and entry point
- Permission handling and image selection
- Theme management
- API client and error handling
- Local storage for history and preferences
- Image compression and metadata utilities
- Screens for Home, Preview, Result, and History

```mermaid
graph TB
App["App.js<br/>Navigation Container"] --> Home["HomeScreen.js"]
App --> Preview["ImagePreviewScreen (referenced)"]
App --> Result["ResultScreen.js"]
App --> History["HistoryScreen (referenced)"]
Home --> PickerHook["useImagePicker.js"]
PickerHook --> Permissions["Permissions via Expo Image Picker"]
PickerHook --> Preview
Preview --> Compress["imageCompression.js"]
Preview --> API["api.js"]
API --> Config["config.js<br/>API_CONFIG, ENDPOINTS"]
API --> Storage["storage.js"]
API --> Colors["colors.js"]
Result --> Sharing["expo-sharing"]
Result --> Storage
ThemeHook["useTheme.js"] --> Colors
ThemeHook --> Storage
```

**Diagram sources**
- [App.js:23-101](file://App.js#L23-L101)
- [src/screens/HomeScreen.js:23-140](file://src/screens/HomeScreen.js#L23-L140)
- [src/screens/ResultScreen.js:23-137](file://src/screens/ResultScreen.js#L23-L137)
- [src/hooks/useImagePicker.js:16-160](file://src/hooks/useImagePicker.js#L16-L160)
- [src/utils/imageCompression.js:9-136](file://src/utils/imageCompression.js#L9-L136)
- [src/services/api.js:5-115](file://src/services/api.js#L5-L115)
- [src/constants/config.js:4-62](file://src/constants/config.js#L4-L62)
- [src/services/storage.js:15-161](file://src/services/storage.js#L15-L161)
- [src/constants/colors.js:3-93](file://src/constants/colors.js#L3-L93)
- [src/hooks/useTheme.js:16-79](file://src/hooks/useTheme.js#L16-L79)

**Section sources**
- [README.md:25-56](file://README.md#L25-L56)
- [package.json:1-33](file://package.json#L1-L33)
- [app.json:1-61](file://app.json#L1-L61)

## Core Components
- Navigation and entry point: Central navigation container and screen routing.
- Theme management: Automatic and manual theme switching with persisted preferences.
- Image picker and permissions: Camera/gallery access with explicit permission requests.
- API client: Axios-based client with interceptors, timeouts, and endpoint configuration.
- Storage: Local persistence for scan history and theme preferences.
- Image compression: Resize and compress images prior to upload; create thumbnails.
- Screens: Home, Preview, Result, and History with clear UX flows.

**Section sources**
- [App.js:23-101](file://App.js#L23-L101)
- [src/hooks/useTheme.js:16-79](file://src/hooks/useTheme.js#L16-L79)
- [src/hooks/useImagePicker.js:16-160](file://src/hooks/useImagePicker.js#L16-L160)
- [src/services/api.js:5-115](file://src/services/api.js#L5-L115)
- [src/services/storage.js:15-161](file://src/services/storage.js#L15-L161)
- [src/utils/imageCompression.js:9-136](file://src/utils/imageCompression.js#L9-L136)
- [src/screens/HomeScreen.js:23-140](file://src/screens/HomeScreen.js#L23-L140)
- [src/screens/ResultScreen.js:23-137](file://src/screens/ResultScreen.js#L23-L137)

## Architecture Overview
The app follows a layered architecture:
- UI Layer: Screens and reusable components
- Services Layer: API client and storage
- Utilities Layer: Image compression and metadata helpers
- Hooks Layer: Cross-cutting concerns (theme, image picker)
- Configuration: Centralized constants for API, images, and app settings

```mermaid
graph TB
UI["UI Screens<br/>Home, Preview, Result, History"] --> Hooks["Hooks<br/>useTheme, useImagePicker"]
Hooks --> Services["Services<br/>api.js, storage.js"]
Services --> Utils["Utilities<br/>imageCompression.js"]
Services --> Config["Constants<br/>config.js, colors.js"]
Services --> External["External APIs<br/>Expo Camera/Image Picker/Media/Library/Sharing"]
```

**Diagram sources**
- [src/screens/HomeScreen.js:23-140](file://src/screens/HomeScreen.js#L23-L140)
- [src/screens/ResultScreen.js:23-137](file://src/screens/ResultScreen.js#L23-L137)
- [src/hooks/useTheme.js:16-79](file://src/hooks/useTheme.js#L16-L79)
- [src/hooks/useImagePicker.js:16-160](file://src/hooks/useImagePicker.js#L16-L160)
- [src/services/api.js:5-115](file://src/services/api.js#L5-L115)
- [src/services/storage.js:15-161](file://src/services/storage.js#L15-L161)
- [src/utils/imageCompression.js:9-136](file://src/utils/imageCompression.js#L9-L136)
- [src/constants/config.js:4-62](file://src/constants/config.js#L4-L62)
- [src/constants/colors.js:3-93](file://src/constants/colors.js#L3-L93)

## Detailed Component Analysis

### API Client and Error Handling
The API client encapsulates:
- Base URL and timeout configuration
- Request/response interceptors for logging and error normalization
- Image upload via multipart/form-data
- Connection test endpoint
- Dynamic base URL updates

```mermaid
sequenceDiagram
participant UI as "UI (Preview)"
participant API as "api.js"
participant AX as "Axios"
participant BE as "Backend API"
UI->>API : "analyzeImage(imageUri)"
API->>API : "getFileInfo(imageUri)"
API->>AX : "POST /predict (multipart/form-data)"
AX-->>API : "Response or Error"
API->>API : "Validate response fields"
API-->>UI : "{prediction, confidence}"
API-->>UI : "Reject with normalized error"
```

**Diagram sources**
- [src/services/api.js:55-88](file://src/services/api.js#L55-L88)
- [src/utils/imageCompression.js:93-120](file://src/utils/imageCompression.js#L93-L120)

**Section sources**
- [src/services/api.js:5-115](file://src/services/api.js#L5-L115)
- [src/constants/config.js:4-20](file://src/constants/config.js#L4-L20)
- [src/utils/imageCompression.js:9-136](file://src/utils/imageCompression.js#L9-L136)

### Image Picker and Permissions
The image picker hook manages:
- Camera and media library permissions
- Launching camera and gallery
- Error handling and user alerts
- Exposing selected image URI to navigation

```mermaid
flowchart TD
Start(["Open Image Picker"]) --> CheckCam["Request Camera Permission"]
CheckCam --> CamGranted{"Granted?"}
CamGranted --> |No| ShowCamAlert["Show Alert and abort"]
CamGranted --> |Yes| LaunchCam["Launch Camera"]
LaunchCam --> CamResult{"Canceled?"}
CamResult --> |Yes| End
CamResult --> |No| GotCamURI["Got Camera URI"]
GotCamURI --> CheckLib["Request Media Permission"]
CheckLib --> LibGranted{"Granted?"}
LibGranted --> |No| ShowLibAlert["Show Alert and abort"]
LibGranted --> |Yes| LaunchLib["Launch Gallery"]
LaunchLib --> LibResult{"Canceled?"}
LibResult --> |Yes| End
LibResult --> |No| GotLibURI["Got Gallery URI"]
GotLibURI --> SetURI["Set imageUri and navigate"]
ShowCamAlert --> End
ShowLibAlert --> End
SetURI --> End(["Done"])
```

**Diagram sources**
- [src/hooks/useImagePicker.js:23-116](file://src/hooks/useImagePicker.js#L23-L116)

**Section sources**
- [src/hooks/useImagePicker.js:16-160](file://src/hooks/useImagePicker.js#L16-L160)
- [app.json:17-58](file://app.json#L17-L58)

### Theme Management
The theme hook:
- Reads system preference and saved theme
- Persists theme changes
- Provides computed colors for UI

```mermaid
flowchart TD
Init(["Mount useTheme"]) --> LoadSaved["Load saved theme from storage"]
LoadSaved --> HasSaved{"Saved theme exists?"}
HasSaved --> |Yes| UseSaved["Use saved theme"]
HasSaved --> |No| UseSystem["Use system color scheme"]
UseSaved --> ComputeColors["Compute Colors for theme"]
UseSystem --> ComputeColors
ComputeColors --> Ready["Provide theme, colors, toggle"]
Ready --> Persist["On change: save to storage"]
Persist --> Ready
```

**Diagram sources**
- [src/hooks/useTheme.js:25-60](file://src/hooks/useTheme.js#L25-L60)
- [src/constants/colors.js:3-93](file://src/constants/colors.js#L3-L93)
- [src/services/storage.js:125-145](file://src/services/storage.js#L125-L145)

**Section sources**
- [src/hooks/useTheme.js:16-79](file://src/hooks/useTheme.js#L16-L79)
- [src/constants/colors.js:3-93](file://src/constants/colors.js#L3-L93)
- [src/services/storage.js:125-145](file://src/services/storage.js#L125-L145)

### Storage and History
Storage service:
- Save, load, delete, and clear scan history
- Save and load theme preference
- Clear all app data

```mermaid
flowchart TD
Save(["saveScan(scanData)"]) --> LoadHist["Load existing history"]
LoadHist --> Prepend["Prepend new scan"]
Prepend --> Limit{"Exceeds max items?"}
Limit --> |Yes| Trim["Trim to max"]
Limit --> |No| Keep["Keep as-is"]
Trim --> Serialize["JSON stringify"]
Keep --> Serialize
Serialize --> Write["AsyncStorage.setItem(HISTORY)"]
Write --> Done(["Success"])
Get(["getScans()"]) --> Read["AsyncStorage.getItem(HISTORY)"]
Read --> Parse{"Found?"}
Parse --> |Yes| ReturnParsed["Return parsed array"]
Parse --> |No| ReturnEmpty["Return []"]
```

**Diagram sources**
- [src/services/storage.js:15-53](file://src/services/storage.js#L15-L53)

**Section sources**
- [src/services/storage.js:15-161](file://src/services/storage.js#L15-L161)
- [src/constants/config.js:38-54](file://src/constants/config.js#L38-L54)

## Dependency Analysis
Key external dependencies and their roles:
- Axios: HTTP client with interceptors and timeouts
- Expo Camera/Image Picker/Media Library/Sharing: Device capabilities and sharing
- AsyncStorage: Local persistence for history and theme
- React Navigation: Screen routing and navigation lifecycle

```mermaid
graph LR
App["App.js"] --> Nav["@react-navigation/native + native-stack"]
App --> ThemeHook["useTheme.js"]
App --> PickerHook["useImagePicker.js"]
PickerHook --> ExpoImgPicker["expo-image-picker"]
PickerHook --> ExpoCamera["expo-camera"]
PickerHook --> ExpoMedia["expo-media-library"]
API["api.js"] --> Axios["axios"]
API --> ImgUtils["imageCompression.js"]
Result["ResultScreen.js"] --> Sharing["expo-sharing"]
Storage["storage.js"] --> AsyncStorage["@react-native-async-storage/async-storage"]
Config["config.js"] --> Colors["colors.js"]
```

**Diagram sources**
- [package.json:11-27](file://package.json#L11-L27)
- [src/services/api.js:1-3](file://src/services/api.js#L1-L3)
- [src/utils/imageCompression.js:1](file://src/utils/imageCompression.js#L1)
- [src/hooks/useImagePicker.js:3](file://src/hooks/useImagePicker.js#L3)
- [src/screens/ResultScreen.js:13](file://src/screens/ResultScreen.js#L13)
- [src/services/storage.js:1](file://src/services/storage.js#L1)
- [src/constants/config.js:4-62](file://src/constants/config.js#L4-L62)
- [src/constants/colors.js:3-93](file://src/constants/colors.js#L3-L93)

**Section sources**
- [package.json:11-27](file://package.json#L11-L27)
- [app.json:38-58](file://app.json#L38-L58)

## Performance Considerations
- Image compression: Resize and compress images before upload to reduce payload size and improve network throughput.
- Timeout tuning: Adjust API timeout to balance responsiveness and long-running predictions.
- Memory management: Avoid retaining large image URIs beyond UI needs; clear selections after navigation.
- Network retries: Implement retry logic at the caller level if needed, considering exponential backoff.
- UI rendering: Keep heavy computations off the UI thread; leverage Expo’s optimized image handling.
- Storage limits: Enforce maximum history items to prevent excessive local storage growth.

[No sources needed since this section provides general guidance]

## Troubleshooting Guide

### Development Environment Issues
- Node.js version conflicts
  - Ensure Node.js v16 or higher as documented in prerequisites.
  - Use a version manager to avoid conflicts across projects.
  - If Metro bundler errors occur, clear caches and reset Metro as documented.

- Expo CLI problems
  - Use npx commands to avoid global CLI conflicts.
  - If bundler fails, clear caches and reset Metro as documented.
  - For iOS builds, ensure CocoaPods installation is performed.

- Platform-specific setup challenges
  - iOS: Install pods and rebuild after adding plugins.
  - Android: Ensure emulator or device is running and connected.
  - Web: Use the web flag to start the web server.

**Section sources**
- [README.md:58-65](file://README.md#L58-L65)
- [README.md:221-234](file://README.md#L221-L234)
- [package.json:5-10](file://package.json#L5-L10)

### API Connection and Network Issues
- Backend not reachable
  - Verify backend is running and accessible on the network.
  - Ensure BASE_URL uses the host’s IP address, not localhost, when testing on physical devices.
  - Confirm devices are on the same network.

- Timeout and slow responses
  - Increase API timeout in configuration if needed.
  - Reduce image size via compression to speed uploads.

- Unexpected response format
  - The API client validates response fields; invalid responses will surface as errors.
  - Inspect logs from request/response interceptors.

- Connection test
  - Use the built-in connection test to verify reachability.

**Section sources**
- [README.md:78-85](file://README.md#L78-L85)
- [README.md:236-240](file://README.md#L236-L240)
- [src/constants/config.js:4-20](file://src/constants/config.js#L4-L20)
- [src/services/api.js:94-105](file://src/services/api.js#L94-L105)
- [src/services/api.js:55-88](file://src/services/api.js#L55-L88)

### Service Integration Failures
- Permissions denied
  - Camera and media library permissions must be granted; the app shows alerts if missing.
  - Re-enable permissions in device settings and retry.

- Sharing unavailable
  - Some platforms may not support sharing; the app checks availability and alerts users.

**Section sources**
- [src/hooks/useImagePicker.js:23-50](file://src/hooks/useImagePicker.js#L23-L50)
- [src/screens/ResultScreen.js:37-58](file://src/screens/ResultScreen.js#L37-L58)
- [app.json:17-58](file://app.json#L17-L58)

### User Experience Issues and Error Messages
- “No response from server. Please check your connection.”
  - Indicates network issues or backend downtime.

- “Invalid response format from server”
  - Returned when the server response lacks required fields.

- “Failed to select image” or “Failed to capture photo”
  - Wraps underlying picker errors; retry after ensuring permissions.

- “Sharing not available”
  - Platform limitation; try another method.

- “Failed to save scan to history” or “Failed to delete scan”
  - Storage errors; check device storage and permissions.

**Section sources**
- [src/services/api.js:32-47](file://src/services/api.js#L32-L47)
- [src/services/api.js:75-87](file://src/services/api.js#L75-L87)
- [src/hooks/useImagePicker.js:77-82](file://src/hooks/useImagePicker.js#L77-L82)
- [src/screens/ResultScreen.js:54-58](file://src/screens/ResultScreen.js#L54-L58)
- [src/services/storage.js:35-38](file://src/services/storage.js#L35-L38)
- [src/services/storage.js:86-89](file://src/services/storage.js#L86-L89)

### Debugging Techniques
- Enable logging
  - Inspect request/response logs printed by interceptors.

- Validate configuration
  - Confirm BASE_URL, endpoints, and timeouts match backend expectations.

- Reproduce with minimal steps
  - Use the connection test to confirm reachability.
  - Try uploading a small, compressed image.

- Inspect storage
  - Verify history and theme entries exist and are parsable.

**Section sources**
- [src/services/api.js:14-31](file://src/services/api.js#L14-L31)
- [src/services/api.js:94-105](file://src/services/api.js#L94-L105)
- [src/constants/config.js:4-20](file://src/constants/config.js#L4-L20)
- [src/services/storage.js:45-53](file://src/services/storage.js#L45-L53)

### Diagnostic Procedures
- Step-by-step verification
  1. Confirm backend is reachable and responding to GET requests.
  2. Verify BASE_URL and endpoint configuration.
  3. Test image selection and compression.
  4. Attempt upload and inspect response validation.
  5. Check storage operations for history and theme.

- Logs and observability
  - Review console logs from interceptors and error handlers.
  - Capture screenshots or short videos of failing flows.

**Section sources**
- [src/services/api.js:94-115](file://src/services/api.js#L94-L115)
- [src/utils/imageCompression.js:9-33](file://src/utils/imageCompression.js#L9-L33)
- [src/services/storage.js:15-53](file://src/services/storage.js#L15-L53)

## FAQ

Q1: Why does the app crash or hang when selecting an image?
- Ensure camera and media permissions are granted; re-open the picker after enabling permissions.

Q2: How do I connect to my backend API?
- Update BASE_URL in configuration to your host’s IP address (not localhost) when testing on a physical device.

Q3: The result screen shows an unexpected error. What should I do?
- Check the backend response format; ensure it includes prediction and confidence fields.

Q4: Can I share analysis results?
- Sharing is supported on most platforms; if unavailable, the app will notify you.

Q5: How can I manage storage usage?
- Clear history to remove stored scan records; the app enforces a maximum number of items.

Q6: Why does the app fail to compress images?
- Compression failures fall back to the original image; try smaller images or adjust compression settings.

Q7: How do I reset the app?
- Use the clear-all-data operation to remove all stored preferences and history.

Q8: What permissions does the app require?
- Camera, Photo Library, and optional Media Library for saving images.

Q9: How do I run on iOS or Android?
- Use the documented Expo commands for platform-specific runs.

Q10: How do I increase the API timeout?
- Modify the timeout value in configuration.

**Section sources**
- [src/hooks/useImagePicker.js:23-50](file://src/hooks/useImagePicker.js#L23-L50)
- [README.md:78-85](file://README.md#L78-L85)
- [src/services/api.js:75-87](file://src/services/api.js#L75-L87)
- [src/screens/ResultScreen.js:37-58](file://src/screens/ResultScreen.js#L37-L58)
- [src/services/storage.js:96-104](file://src/services/storage.js#L96-L104)
- [src/utils/imageCompression.js:28-33](file://src/utils/imageCompression.js#L28-L33)
- [src/services/storage.js:151-160](file://src/services/storage.js#L151-L160)
- [app.json:17-58](file://app.json#L17-L58)
- [package.json:5-10](file://package.json#L5-L10)
- [src/constants/config.js:15-16](file://src/constants/config.js#L15-L16)

## Security, Privacy, and Compliance
- Data minimization: Only upload images necessary for analysis; avoid sensitive content.
- Local storage: History and preferences are stored locally; clear data if needed.
- Permissions: Respect user consent for camera and media access; the app requests permissions explicitly.
- Network security: Ensure backend communication occurs over secure channels when applicable.
- Compliance: Adhere to platform guidelines for permissions and data handling; consult legal/compliance teams for jurisdiction-specific requirements.

[No sources needed since this section provides general guidance]

## Conclusion
This guide consolidates practical steps to troubleshoot and optimize the AI Steganography Detection App. By validating environment setup, configuring the API correctly, managing permissions and storage, and leveraging the built-in diagnostics, most issues can be resolved efficiently. For persistent problems, collect logs and reproduce with minimal steps to isolate causes.