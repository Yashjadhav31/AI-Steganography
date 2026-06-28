# Services Layer

<cite>
**Referenced Files in This Document**
- [App.js](file://App.js)
- [api.js](file://src/services/api.js)
- [storage.js](file://src/services/storage.js)
- [config.js](file://src/constants/config.js)
- [imageCompression.js](file://src/utils/imageCompression.js)
- [ImagePreviewScreen.js](file://src/screens/ImagePreviewScreen.js)
- [HistoryScreen.js](file://src/screens/HistoryScreen.js)
- [useImagePicker.js](file://src/hooks/useImagePicker.js)
- [useTheme.js](file://src/hooks/useTheme.js)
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
This document provides comprehensive documentation for the services layer of the AI Steganography Detection App. It focuses on:
- API integration service built with Axios, including HTTP client configuration, request/response handling, and error management.
- Storage service implementation using AsyncStorage for local data persistence, including data serialization, backup strategies, and cleanup policies.
- Service architecture patterns, dependency injection, and integration with other application layers.
- Service initialization, configuration management, and testing strategies.
- API endpoint specifications, request/response schemas, and authentication requirements.
- Service performance optimization, caching strategies, and offline handling capabilities.

## Project Structure
The services layer resides under src/services and integrates with screens, hooks, and utilities. The main integration points are:
- App.js orchestrates navigation and passes theme and image selection hooks to screens.
- ImagePreviewScreen uses the API service to analyze images and the storage service to persist results.
- HistoryScreen reads persisted scan history from storage.
- useImagePicker and useTheme hooks manage UI state and persist preferences.

```mermaid
graph TB
subgraph "App Layer"
App["App.js"]
end
subgraph "Screens"
Home["HomeScreen.js"]
ImagePreview["ImagePreviewScreen.js"]
Result["ResultScreen.js"]
History["HistoryScreen.js"]
end
subgraph "Services"
APIService["api.js"]
StorageService["storage.js"]
end
subgraph "Utilities"
ImageUtils["imageCompression.js"]
end
subgraph "Hooks"
ImagePickerHook["useImagePicker.js"]
ThemeHook["useTheme.js"]
end
subgraph "Constants"
Config["config.js"]
end
App --> Home
App --> ImagePreview
App --> Result
App --> History
Home --> ImagePickerHook
ImagePreview --> APIService
ImagePreview --> StorageService
ImagePreview --> ImageUtils
History --> StorageService
APIService --> Config
StorageService --> Config
ThemeHook --> StorageService
```

**Diagram sources**
- [App.js:1-102](file://App.js#L1-L102)
- [ImagePreviewScreen.js:1-287](file://src/screens/ImagePreviewScreen.js#L1-L287)
- [HistoryScreen.js:1-257](file://src/screens/HistoryScreen.js#L1-L257)
- [api.js:1-116](file://src/services/api.js#L1-L116)
- [storage.js:1-161](file://src/services/storage.js#L1-L161)
- [imageCompression.js:1-136](file://src/utils/imageCompression.js#L1-L136)
- [useImagePicker.js:1-160](file://src/hooks/useImagePicker.js#L1-L160)
- [useTheme.js:1-79](file://src/hooks/useTheme.js#L1-L79)
- [config.js:1-62](file://src/constants/config.js#L1-L62)

**Section sources**
- [App.js:1-102](file://App.js#L1-L102)
- [config.js:1-62](file://src/constants/config.js#L1-L62)

## Core Components
- API Service (Axios client): Provides HTTP client configuration, request/response interceptors, image analysis, connectivity testing, and base URL updates.
- Storage Service (AsyncStorage): Handles saving, retrieving, updating, and deleting scan history; persists theme preferences; and clears app data.
- Configuration Constants: Centralized API endpoints, timeouts, limits, and storage keys.
- Image Compression Utilities: Preprocessing helpers for upload optimization.
- Integration Hooks: Image picker and theme management that rely on storage services.

Key responsibilities:
- API Service: Encapsulates network concerns, error normalization, and response validation.
- Storage Service: Encapsulates persistence concerns, serialization, and cleanup policies.
- Configuration: Defines runtime behavior and keys used across services.

**Section sources**
- [api.js:1-116](file://src/services/api.js#L1-L116)
- [storage.js:1-161](file://src/services/storage.js#L1-L161)
- [config.js:1-62](file://src/constants/config.js#L1-L62)
- [imageCompression.js:1-136](file://src/utils/imageCompression.js#L1-L136)
- [useImagePicker.js:1-160](file://src/hooks/useImagePicker.js#L1-L160)
- [useTheme.js:1-79](file://src/hooks/useTheme.js#L1-L79)

## Architecture Overview
The services layer follows a clean separation of concerns:
- API Service encapsulates HTTP communication and response normalization.
- Storage Service encapsulates persistence and data lifecycle.
- Screens depend on services for data operations.
- Hooks integrate services into UI state management.

```mermaid
sequenceDiagram
participant User as "User"
participant Home as "HomeScreen"
participant Picker as "useImagePicker"
participant Preview as "ImagePreviewScreen"
participant API as "api.js"
participant Utils as "imageCompression.js"
participant Store as "storage.js"
User->>Home : "Open app"
Home->>Picker : "Show image picker options"
Picker-->>Home : "Selected image URI"
Home->>Preview : "Navigate with image URI"
Preview->>Utils : "compressImage()"
Utils-->>Preview : "Compressed URI"
Preview->>API : "analyzeImage(compressedUri)"
API-->>Preview : "{prediction, confidence}"
Preview->>Store : "saveScan(scanData)"
Store-->>Preview : "Success"
Preview-->>User : "Navigate to Result"
```

**Diagram sources**
- [ImagePreviewScreen.js:53-96](file://src/screens/ImagePreviewScreen.js#L53-L96)
- [api.js:55-88](file://src/services/api.js#L55-L88)
- [storage.js:15-39](file://src/services/storage.js#L15-L39)
- [imageCompression.js:9-33](file://src/utils/imageCompression.js#L9-L33)

## Detailed Component Analysis

### API Integration Service
Responsibilities:
- Create and configure Axios client with base URL, timeout, and default headers.
- Log requests and responses via interceptors.
- Normalize errors from server responses, network failures, and unexpected conditions.
- Provide image analysis endpoint with multipart/form-data uploads.
- Provide connectivity test and dynamic base URL updates.

HTTP Client Configuration:
- Base URL sourced from configuration constants.
- Timeout configured for long-running uploads.
- Default Accept header set to JSON.

Interceptors:
- Request interceptor logs method and URL.
- Response interceptor logs status and data; normalizes errors:
  - Server error responses: extracts error message from response body or status.
  - Network errors: indicates no response from server.
  - Other errors: propagates message.

Endpoints and Payloads:
- Endpoint: POST /predict
- Request: multipart/form-data with image field.
- Response: { prediction: string, confidence: number }
- Validation: Ensures presence of prediction and numeric confidence.

Connectivity and Configuration:
- testConnection: GET "/" returns true if any response is received.
- updateBaseUrl: Dynamically updates base URL for settings.

Error Management:
- Centralized error handling in response interceptor.
- Explicit validation of response shape.
- Propagation of meaningful error messages to callers.

Integration Points:
- Called by ImagePreviewScreen during analysis.
- Used by ResultScreen indirectly via navigation flow.

```mermaid
flowchart TD
Start(["analyzeImage(imageUri)"]) --> GetInfo["Get file info"]
GetInfo --> BuildFormData["Build FormData with image"]
BuildFormData --> PostReq["POST /predict"]
PostReq --> Resp{"Response OK?"}
Resp --> |No| HandleErr["Normalize error<br/>and reject"]
Resp --> |Yes| Validate["Validate response shape"]
Validate --> Valid{"Valid?"}
Valid --> |No| ThrowInvalid["Throw invalid response format"]
Valid --> |Yes| ReturnRes["Return {prediction, confidence}"]
HandleErr --> End(["End"])
ThrowInvalid --> End
ReturnRes --> End
```

**Diagram sources**
- [api.js:55-88](file://src/services/api.js#L55-L88)

**Section sources**
- [api.js:1-116](file://src/services/api.js#L1-L116)
- [config.js:4-20](file://src/constants/config.js#L4-L20)
- [ImagePreviewScreen.js:66-78](file://src/screens/ImagePreviewScreen.js#L66-L78)

### Storage Service (AsyncStorage)
Responsibilities:
- Persist scan history with automatic ordering and size limits.
- Retrieve, filter, and delete individual scans.
- Clear history and clear all app data.
- Persist and retrieve theme preferences.
- Provide history count.

Data Model:
- Scan object: { id, imageUri, thumbnailUri, prediction, confidence, timestamp }.
- Keys: HISTORY, THEME.

Operations:
- saveScan: Append new scan to front, enforce limit, serialize to JSON.
- getScans: Deserialize JSON or return empty array.
- getScanById: Filter scans by id.
- deleteScan: Remove by id and rewrite storage.
- clearHistory: Remove history key.
- getHistoryCount: Count items.
- saveTheme/getTheme: Persist/retrieve theme preference.
- clearAllData: Remove all storage keys.

Cleanup Policies:
- Automatic truncation to maximum history items.
- Manual clear history and clear all data for reset scenarios.

Backup Strategies:
- Single AsyncStorage key per category (HISTORY, THEME).
- JSON serialization ensures structured persistence.

```mermaid
flowchart TD
SaveStart["saveScan(scanData)"] --> LoadHist["Load existing history"]
LoadHist --> Prepend["Prepend new scan"]
Prepend --> Limit{"Exceeds max items?"}
Limit --> |Yes| Truncate["Pop last item"]
Limit --> |No| SkipTrunc["Skip truncation"]
Truncate --> Serialize["JSON.stringify(history)"]
SkipTrunc --> Serialize
Serialize --> Write["AsyncStorage.setItem(HISTORY, json)"]
Write --> Done(["Done"])
```

**Diagram sources**
- [storage.js:15-39](file://src/services/storage.js#L15-L39)
- [config.js:38-54](file://src/constants/config.js#L38-L54)

**Section sources**
- [storage.js:1-161](file://src/services/storage.js#L1-L161)
- [config.js:38-54](file://src/constants/config.js#L38-L54)

### Configuration Management
- API_CONFIG: Base URL, endpoints, timeout, and file size limits.
- IMAGE_CONFIG: Compression and thumbnail sizing.
- STORAGE_KEYS: AsyncStorage keys for HISTORY and THEME.
- APP_CONFIG: Max history items, app metadata.

Initialization:
- API client reads BASE_URL and TIMEOUT from configuration.
- Endpoints are centralized under ENDPOINTS.

Testing:
- updateBaseUrl enables runtime configuration changes for settings.

**Section sources**
- [config.js:1-62](file://src/constants/config.js#L1-L62)
- [api.js:6-12](file://src/services/api.js#L6-L12)

### Integration with Application Layers
- App.js: Orchestrates navigation and passes theme and image picker hooks to screens.
- ImagePreviewScreen: Uses API service for analysis, storage service for persistence, and imageCompression utilities for preprocessing.
- HistoryScreen: Reads persisted history via storage service.
- useImagePicker: Manages image selection and navigates to preview.
- useTheme: Loads/saves theme preference via storage service.

```mermaid
classDiagram
class APIService {
+analyzeImage(imageUri)
+testConnection()
+updateBaseUrl(newBaseUrl)
}
class StorageService {
+saveScan(scanData)
+getScans()
+getScanById(id)
+deleteScan(id)
+clearHistory()
+getHistoryCount()
+saveTheme(theme)
+getTheme()
+clearAllData()
}
class ImagePreviewScreen {
+handleAnalyze()
}
class HistoryScreen {
+loadScans()
}
class ImageCompression {
+compressImage(uri)
+createThumbnail(uri)
+getImageDimensions(uri)
}
ImagePreviewScreen --> APIService : "uses"
ImagePreviewScreen --> StorageService : "persists"
ImagePreviewScreen --> ImageCompression : "preprocesses"
HistoryScreen --> StorageService : "reads"
```

**Diagram sources**
- [api.js:55-113](file://src/services/api.js#L55-L113)
- [storage.js:15-160](file://src/services/storage.js#L15-L160)
- [imageCompression.js:9-86](file://src/utils/imageCompression.js#L9-L86)
- [ImagePreviewScreen.js:53-96](file://src/screens/ImagePreviewScreen.js#L53-L96)
- [HistoryScreen.js:35-46](file://src/screens/HistoryScreen.js#L35-L46)

**Section sources**
- [App.js:23-101](file://App.js#L23-L101)
- [ImagePreviewScreen.js:53-96](file://src/screens/ImagePreviewScreen.js#L53-L96)
- [HistoryScreen.js:23-46](file://src/screens/HistoryScreen.js#L23-L46)
- [useImagePicker.js:16-160](file://src/hooks/useImagePicker.js#L16-L160)
- [useTheme.js:16-79](file://src/hooks/useTheme.js#L16-L79)

## Dependency Analysis
External dependencies:
- axios: HTTP client for API service.
- @react-native-async-storage/async-storage: Local storage for storage service.
- expo-image-manipulator: Image compression and thumbnail creation.
- expo-image-picker: Image selection and camera capture.
- react-native and react: UI framework.

Internal dependencies:
- API service depends on configuration constants and image compression utilities.
- Storage service depends on configuration constants.
- Screens depend on services and hooks.

```mermaid
graph LR
Package["package.json"] --> Axios["axios"]
Package --> AsyncStorage["@react-native-async-storage/async-storage"]
Package --> ExpoImageManipulator["expo-image-manipulator"]
Package --> ExpoImagePicker["expo-image-picker"]
APIService["api.js"] --> Axios
APIService --> Config["config.js"]
APIService --> ImageUtils["imageCompression.js"]
StorageService["storage.js"] --> AsyncStorage
StorageService --> Config
ImagePreview["ImagePreviewScreen.js"] --> APIService
ImagePreview --> StorageService
ImagePreview --> ImageUtils
History["HistoryScreen.js"] --> StorageService
```

**Diagram sources**
- [package.json:11-26](file://package.json#L11-L26)
- [api.js:1-3](file://src/services/api.js#L1-L3)
- [storage.js:1-2](file://src/services/storage.js#L1-L2)
- [config.js:1-62](file://src/constants/config.js#L1-L62)
- [imageCompression.js:1-2](file://src/utils/imageCompression.js#L1-L2)

**Section sources**
- [package.json:11-26](file://package.json#L11-L26)
- [api.js:1-3](file://src/services/api.js#L1-L3)
- [storage.js:1-2](file://src/services/storage.js#L1-L2)

## Performance Considerations
- Image preprocessing: Compress images before upload to reduce payload size and improve upload speed.
- Storage limits: Enforce maximum history items to prevent excessive memory usage.
- Request timeouts: Configure appropriate timeouts for network reliability.
- Interceptors: Logging can be removed or gated in production builds to reduce overhead.
- Offline handling: Connectivity testing helps inform users when the server is unreachable.

[No sources needed since this section provides general guidance]

## Troubleshooting Guide
Common issues and resolutions:
- API request failures:
  - Verify BASE_URL and network connectivity.
  - Check response interceptor logs for normalized error messages.
- Invalid response format:
  - Ensure server returns { prediction, confidence }.
- Storage errors:
  - Confirm AsyncStorage availability and sufficient storage space.
  - Use clearAllData for recovery in extreme cases.
- Permission errors:
  - Camera and media library permissions must be granted for image selection.

**Section sources**
- [api.js:26-48](file://src/services/api.js#L26-L48)
- [api.js:75-78](file://src/services/api.js#L75-L78)
- [storage.js:35-38](file://src/services/storage.js#L35-L38)
- [useImagePicker.js:23-50](file://src/hooks/useImagePicker.js#L23-L50)

## Conclusion
The services layer provides a robust foundation for network and persistence operations:
- API service encapsulates HTTP concerns with clear error handling and validation.
- Storage service offers reliable local persistence with sensible defaults and cleanup policies.
- Integration with screens and hooks ensures a cohesive user experience.
- Configuration-driven design enables easy customization and testing.

[No sources needed since this section summarizes without analyzing specific files]

## Appendices

### API Endpoint Specifications
- Endpoint: POST /predict
- Authentication: Not specified in current implementation.
- Request Body: multipart/form-data with field "image".
- Response: JSON with fields prediction (string) and confidence (number).

**Section sources**
- [config.js:11-13](file://src/constants/config.js#L11-L13)
- [api.js:69-73](file://src/services/api.js#L69-L73)
- [api.js:80-83](file://src/services/api.js#L80-L83)

### Request/Response Schemas
- Request: FormData with image field.
- Response: { prediction: string, confidence: number }

Validation:
- Response shape validated before returning.

**Section sources**
- [api.js:62-66](file://src/services/api.js#L62-L66)
- [api.js:75-78](file://src/services/api.js#L75-L78)

### Testing Strategies
- Unit tests for API service:
  - Mock Axios interceptors and endpoints.
  - Validate response normalization and error handling.
- Unit tests for storage service:
  - Mock AsyncStorage.setItem/getItem/multiRemove.
  - Validate serialization/deserialization and truncation logic.
- Integration tests:
  - End-to-end flow from image selection to result display.
  - Verify persistence of scan history and theme preferences.

[No sources needed since this section provides general guidance]