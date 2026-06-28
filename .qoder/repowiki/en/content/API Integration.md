# API Integration

<cite>
**Referenced Files in This Document**
- [App.js](file://App.js)
- [api.js](file://src/services/api.js)
- [config.js](file://src/constants/config.js)
- [imageCompression.js](file://src/utils/imageCompression.js)
- [storage.js](file://src/services/storage.js)
- [useImagePicker.js](file://src/hooks/useImagePicker.js)
- [HomeScreen.js](file://src/screens/HomeScreen.js)
- [ImagePreviewScreen.js](file://src/screens/ImagePreviewScreen.js)
- [ResultScreen.js](file://src/screens/ResultScreen.js)
- [HistoryScreen.js](file://src/screens/HistoryScreen.js)
- [Button.js](file://src/components/Button.js)
- [ResultCard.js](file://src/components/ResultCard.js)
- [package.json](file://package.json)
- [README.md](file://README.md)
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
This document provides comprehensive API integration documentation for the AI Steganography Detection App. It covers the external API integration for AI-powered steganography analysis, including endpoint specifications, request/response schemas, authentication mechanisms, client configuration, connection handling, error recovery, and best practices. It also documents usage examples, parameter validation, response processing, performance optimization, caching strategies, offline handling, and troubleshooting guidance.

## Project Structure
The app is a React Native application built with Expo. The API integration is encapsulated in a dedicated service module and is used by the screens and hooks throughout the app. Configuration constants define the API base URL, endpoints, timeouts, and limits. Utility functions handle image compression and metadata extraction prior to upload.

```mermaid
graph TB
subgraph "App Layer"
App["App.js"]
Screens["Screens<br/>HomeScreen, ImagePreviewScreen, ResultScreen, HistoryScreen"]
Components["UI Components<br/>Button, ResultCard"]
Hooks["Custom Hooks<br/>useImagePicker"]
end
subgraph "Services"
APIService["API Service<br/>api.js"]
StorageService["Storage Service<br/>storage.js"]
end
subgraph "Utilities"
ImageUtils["Image Utilities<br/>imageCompression.js"]
end
subgraph "Configuration"
Config["Constants<br/>config.js"]
end
App --> Screens
Screens --> APIService
Screens --> StorageService
Screens --> Components
Screens --> Hooks
APIService --> ImageUtils
APIService --> Config
StorageService --> Config
Hooks --> Config
```

**Diagram sources**
- [App.js:1-102](file://App.js#L1-L102)
- [api.js:1-116](file://src/services/api.js#L1-L116)
- [config.js:1-62](file://src/constants/config.js#L1-L62)
- [imageCompression.js:1-136](file://src/utils/imageCompression.js#L1-L136)
- [storage.js:1-161](file://src/services/storage.js#L1-L161)
- [useImagePicker.js:1-160](file://src/hooks/useImagePicker.js#L1-L160)
- [HomeScreen.js:1-244](file://src/screens/HomeScreen.js#L1-L244)
- [ImagePreviewScreen.js:1-287](file://src/screens/ImagePreviewScreen.js#L1-L287)
- [ResultScreen.js:1-197](file://src/screens/ResultScreen.js#L1-L197)
- [HistoryScreen.js:1-257](file://src/screens/HistoryScreen.js#L1-L257)
- [Button.js:1-135](file://src/components/Button.js#L1-L135)
- [ResultCard.js:1-169](file://src/components/ResultCard.js#L1-L169)

**Section sources**
- [App.js:1-102](file://App.js#L1-L102)
- [README.md:25-56](file://README.md#L25-L56)

## Core Components
- API Service: Provides Axios-based HTTP client with interceptors for logging and error handling, and functions for image analysis and connectivity testing.
- Configuration: Centralized API configuration including base URL, endpoint, timeout, and file size limits.
- Image Utilities: Handles compression, thumbnail creation, dimension extraction, and file info preparation for multipart uploads.
- Storage Service: Manages local persistence of scan history and preferences using AsyncStorage.
- Screens: Orchestrate the API flow, including image selection, compression, upload, result rendering, and history management.
- Hooks: Manage image picker permissions and selection, integrating with the API service indirectly via screen navigation.

Key responsibilities:
- API Service: Construct requests, validate responses, and centralize error handling.
- Image Utilities: Prepare images for optimal upload performance and compliance with backend expectations.
- Storage Service: Persist results locally for offline access and history browsing.
- Screens: Coordinate UI state, user actions, and API interactions.

**Section sources**
- [api.js:50-116](file://src/services/api.js#L50-L116)
- [config.js:4-20](file://src/constants/config.js#L4-L20)
- [imageCompression.js:9-136](file://src/utils/imageCompression.js#L9-L136)
- [storage.js:15-161](file://src/services/storage.js#L15-L161)
- [useImagePicker.js:16-160](file://src/hooks/useImagePicker.js#L16-L160)

## Architecture Overview
The app follows a layered architecture:
- Presentation Layer: Screens and components manage UI state and user interactions.
- Business Logic Layer: Screens orchestrate the flow, invoking image utilities and the API service.
- Integration Layer: API service encapsulates HTTP communication and error handling.
- Persistence Layer: Storage service manages local data.

```mermaid
sequenceDiagram
participant User as "User"
participant Home as "HomeScreen"
participant Preview as "ImagePreviewScreen"
participant Utils as "ImageCompression"
participant API as "api.js"
participant Storage as "storage.js"
participant Result as "ResultScreen"
User->>Home : "Open app"
Home->>Preview : "Navigate to preview"
Preview->>Utils : "compressImage(imageUri)"
Utils-->>Preview : "compressedUri"
Preview->>API : "analyzeImage(compressedUri)"
API-->>Preview : "{prediction, confidence}"
Preview->>Storage : "saveScan(scanData)"
Preview->>Result : "Navigate with result"
Result-->>User : "Show prediction and confidence"
```

**Diagram sources**
- [ImagePreviewScreen.js:53-96](file://src/screens/ImagePreviewScreen.js#L53-L96)
- [api.js:55-88](file://src/services/api.js#L55-L88)
- [imageCompression.js:9-33](file://src/utils/imageCompression.js#L9-L33)
- [storage.js:15-39](file://src/services/storage.js#L15-L39)
- [ResultScreen.js:23-137](file://src/screens/ResultScreen.js#L23-L137)

## Detailed Component Analysis

### API Service
The API service defines a centralized Axios client with request/response interceptors for logging and robust error handling. It exposes two primary functions:
- analyzeImage(imageUri): Composes a multipart/form-data request with the image file and validates the response shape.
- testConnection(): Validates reachability by attempting a GET request to the base URL.

```mermaid
flowchart TD
Start(["analyzeImage(imageUri)"]) --> GetInfo["Get file info<br/>getFileInfo(imageUri)"]
GetInfo --> CreateFormData["Create FormData<br/>append image"]
CreateFormData --> PostRequest["POST /predict<br/>multipart/form-data"]
PostRequest --> ValidateResp{"Response valid?<br/>Has prediction and numeric confidence"}
ValidateResp --> |No| ThrowErr["Throw error"]
ValidateResp --> |Yes| ReturnRes["Return {prediction, confidence}"]
ThrowErr --> End(["End"])
ReturnRes --> End
```

**Diagram sources**
- [api.js:55-88](file://src/services/api.js#L55-L88)
- [imageCompression.js:93-120](file://src/utils/imageCompression.js#L93-L120)

Key behaviors:
- Request Interceptor: Logs method and URL; forwards errors to reject chain.
- Response Interceptor: Logs status and data; handles server errors, network errors, and unexpected conditions.
- analyzeImage: Uses getFileInfo to construct a valid multipart payload; enforces response schema validation.
- testConnection: Attempts a GET to the base URL; returns true if any response is received.

Security and error handling:
- No authentication headers are set by default; authentication must be configured externally if required by the backend.
- Errors are normalized and surfaced to callers with meaningful messages.

**Section sources**
- [api.js:6-48](file://src/services/api.js#L6-L48)
- [api.js:55-88](file://src/services/api.js#L55-L88)
- [api.js:94-105](file://src/services/api.js#L94-L105)

### Configuration
The configuration module centralizes API settings:
- BASE_URL: Target backend host; defaults to localhost and should be updated for production or device testing.
- ENDPOINTS.PREDICT: Endpoint for steganography analysis.
- TIMEOUT: Request timeout in milliseconds.
- MAX_FILE_SIZE: Maximum file size limit in MB.
- IMAGE_CONFIG: Controls compression quality, dimensions, and thumbnail size.
- STORAGE_KEYS: Keys for AsyncStorage.
- APP_CONFIG: App metadata and limits.

Best practices:
- Update BASE_URL to match the backend deployment target.
- Ensure TIMEOUT accommodates image upload and processing latency.
- Respect MAX_FILE_SIZE to prevent oversized uploads.

**Section sources**
- [config.js:4-20](file://src/constants/config.js#L4-L20)
- [config.js:22-36](file://src/constants/config.js#L22-L36)
- [config.js:38-62](file://src/constants/config.js#L38-L62)

### Image Utilities
Image utilities prepare images for upload:
- compressImage(imageUri): Resizes and compresses images to reduce upload size.
- createThumbnail(imageUri): Produces a smaller thumbnail for history display.
- getImageDimensions(imageUri): Retrieves width and height.
- getFileInfo(imageUri): Builds a file descriptor with URI, name, and MIME type.
- formatFileSize(bytes): Formats human-readable file sizes.

Integration:
- ImagePreviewScreen invokes compressImage and createThumbnail before calling analyzeImage.
- getFileInfo is used internally by analyzeImage to attach the correct file metadata.

**Section sources**
- [imageCompression.js:9-33](file://src/utils/imageCompression.js#L9-L33)
- [imageCompression.js:40-63](file://src/utils/imageCompression.js#L40-L63)
- [imageCompression.js:70-86](file://src/utils/imageCompression.js#L70-L86)
- [imageCompression.js:93-120](file://src/utils/imageCompression.js#L93-L120)
- [imageCompression.js:127-135](file://src/utils/imageCompression.js#L127-L135)

### Storage Service
The storage service persists scan history and preferences:
- saveScan(scanData): Adds a new scan to the beginning of the list, respecting a maximum history count.
- getScans(): Retrieves all stored scans.
- getScanById(id): Fetches a specific scan by ID.
- deleteScan(id): Removes a scan by ID.
- clearHistory(): Deletes all history entries.
- getHistoryCount(): Returns the number of stored scans.
- saveTheme(theme) and getTheme(): Persist and retrieve theme preference.
- clearAllData(): Removes all app data keys.

Offline handling:
- Results are stored locally for offline access and history browsing.
- History is managed independently of network availability.

**Section sources**
- [storage.js:15-39](file://src/services/storage.js#L15-L39)
- [storage.js:45-53](file://src/services/storage.js#L45-L53)
- [storage.js:60-68](file://src/services/storage.js#L60-L68)
- [storage.js:75-90](file://src/services/storage.js#L75-L90)
- [storage.js:96-104](file://src/services/storage.js#L96-L104)
- [storage.js:110-118](file://src/services/storage.js#L110-L118)
- [storage.js:125-145](file://src/services/storage.js#L125-L145)
- [storage.js:151-160](file://src/services/storage.js#L151-L160)

### Screens and Navigation Flow
- HomeScreen: Provides navigation to image selection and history.
- ImagePreviewScreen: Displays selected image, shows details, compresses and uploads the image, saves results, and navigates to the result screen.
- ResultScreen: Renders prediction, confidence, and sharing options.
- HistoryScreen: Lists previous scans, supports refresh, deletion, and clearing.

```mermaid
sequenceDiagram
participant Home as "HomeScreen"
participant Preview as "ImagePreviewScreen"
participant API as "api.js"
participant Storage as "storage.js"
participant Result as "ResultScreen"
Home->>Preview : "Navigate with imageUri"
Preview->>API : "analyzeImage(compressedUri)"
API-->>Preview : "Result {prediction, confidence}"
Preview->>Storage : "saveScan(scanData)"
Preview->>Result : "Navigate with result"
Result-->>User : "Display result"
```

**Diagram sources**
- [HomeScreen.js:30-36](file://src/screens/HomeScreen.js#L30-L36)
- [ImagePreviewScreen.js:53-96](file://src/screens/ImagePreviewScreen.js#L53-L96)
- [api.js:55-88](file://src/services/api.js#L55-L88)
- [storage.js:15-39](file://src/services/storage.js#L15-L39)
- [ResultScreen.js:23-137](file://src/screens/ResultScreen.js#L23-L137)

**Section sources**
- [HomeScreen.js:23-140](file://src/screens/HomeScreen.js#L23-L140)
- [ImagePreviewScreen.js:28-200](file://src/screens/ImagePreviewScreen.js#L28-L200)
- [ResultScreen.js:23-137](file://src/screens/ResultScreen.js#L23-L137)
- [HistoryScreen.js:23-200](file://src/screens/HistoryScreen.js#L23-L200)

### Authentication Mechanisms
- Current implementation: No authentication headers are attached by default in the API service.
- Recommendation: If the backend requires authentication, configure the Axios client with Authorization headers or integrate with an auth provider. Update the API service to inject credentials consistently.

[No sources needed since this section provides general guidance]

### Rate Limiting Considerations
- The app does not implement client-side rate limiting. If the backend enforces rate limits, implement retry with exponential backoff and user feedback.
- Consider batching requests and deferring analysis until network conditions improve.

[No sources needed since this section provides general guidance]

### Security Best Practices
- Transport security: Use HTTPS endpoints in production.
- Input sanitization: Validate and sanitize filenames and MIME types before upload.
- Error handling: Avoid leaking sensitive information in error messages; log securely and present user-friendly messages.
- Data retention: Provide users with controls to clear history and preferences.

[No sources needed since this section provides general guidance]

### API Usage Examples
- Endpoint: POST /predict
- Request body: multipart/form-data with field image (file)
- Response: JSON with fields prediction and confidence
- Error response: JSON with field error

Example flow:
- Select image via HomeScreen and navigate to ImagePreviewScreen.
- Compress and upload image; receive prediction and confidence.
- Save scan to history; view result on ResultScreen.

**Section sources**
- [README.md:108-131](file://README.md#L108-L131)
- [ImagePreviewScreen.js:53-96](file://src/screens/ImagePreviewScreen.js#L53-L96)
- [api.js:55-88](file://src/services/api.js#L55-L88)

### Parameter Validation
- analyzeImage validates that the response contains prediction and a numeric confidence.
- getFileInfo determines MIME type based on file extension.
- Image utilities enforce compression and dimension limits.

**Section sources**
- [api.js:75-78](file://src/services/api.js#L75-L78)
- [imageCompression.js:93-120](file://src/utils/imageCompression.js#L93-L120)
- [config.js:18-20](file://src/constants/config.js#L18-L20)

### Response Processing
- ResultScreen renders prediction and confidence, including a confidence description and progress bar.
- HistoryScreen displays thumbnails, predictions, confidence, and timestamps.

**Section sources**
- [ResultScreen.js:23-137](file://src/screens/ResultScreen.js#L23-L137)
- [ResultCard.js:16-98](file://src/components/ResultCard.js#L16-L98)
- [HistoryScreen.js:117-143](file://src/screens/HistoryScreen.js#L117-L143)

## Dependency Analysis
External dependencies relevant to API integration:
- axios: HTTP client for API calls.
- expo-image-manipulator: Image compression and manipulation.
- expo-image-picker: Image selection and camera capture.
- @react-native-async-storage/async-storage: Local storage for history.

```mermaid
graph LR
Package["package.json"]
Axios["axios"]
ImageManip["expo-image-manipulator"]
ImagePick["expo-image-picker"]
AsyncStore["@react-native-async-storage/async-storage"]
Package --> Axios
Package --> ImageManip
Package --> ImagePick
Package --> AsyncStore
```

**Diagram sources**
- [package.json:11-26](file://package.json#L11-L26)

**Section sources**
- [package.json:11-26](file://package.json#L11-L26)

## Performance Considerations
- Image compression: Reduce upload size and latency by resizing and compressing images before upload.
- Timeout tuning: Adjust API_CONFIG.TIMEOUT to accommodate network conditions and processing time.
- Caching: While the backend is responsible for caching, the app can cache thumbnails locally for quick history rendering.
- Offline handling: Persist results locally so users can review history without network connectivity.
- Retry strategies: Implement retry with exponential backoff for transient failures.

[No sources needed since this section provides general guidance]

## Troubleshooting Guide
Common issues and resolutions:
- API connection failures:
  - Ensure the backend is running and reachable.
  - Verify BASE_URL points to the correct host/IP and port.
  - Confirm devices are on the same network; use device IP for physical devices.
- Network errors:
  - Check timeout settings and retry logic.
  - Inspect response interceptor logs for server error details.
- Permission issues:
  - Camera and media library permissions are requested automatically; ensure permissions are granted.
- Image upload problems:
  - Validate file size against MAX_FILE_SIZE.
  - Confirm MIME type resolution and file name handling.

**Section sources**
- [README.md:236-240](file://README.md#L236-L240)
- [api.js:32-47](file://src/services/api.js#L32-L47)
- [useImagePicker.js:23-50](file://src/hooks/useImagePicker.js#L23-L50)
- [config.js:18-20](file://src/constants/config.js#L18-L20)

## Conclusion
The AI Steganography Detection App integrates with an external AI backend via a clean, configurable API service. The architecture separates concerns across presentation, business logic, integration, and persistence layers. By leveraging image compression, robust error handling, and local storage, the app delivers a responsive and reliable user experience. For production deployments, ensure secure transport, proper authentication, and thoughtful rate limiting and caching strategies.

## Appendices

### API Endpoint Specifications
- Base URL: Defined by API_CONFIG.BASE_URL
- Endpoint: POST /predict
- Request: multipart/form-data with field image (file)
- Response: JSON with fields prediction and confidence
- Error Response: JSON with field error

**Section sources**
- [config.js:4-13](file://src/constants/config.js#L4-L13)
- [README.md:108-131](file://README.md#L108-L131)

### Client Configuration
- API base URL: Update API_CONFIG.BASE_URL for backend deployment.
- Timeout: Adjust API_CONFIG.TIMEOUT for network conditions.
- File size limit: Configure API_CONFIG.MAX_FILE_SIZE to control upload size.
- Image compression: Tune IMAGE_CONFIG for quality and dimensions.

**Section sources**
- [config.js:4-20](file://src/constants/config.js#L4-L20)
- [config.js:22-36](file://src/constants/config.js#L22-L36)

### Error Recovery Strategies
- Request/response interceptors normalize errors and surface actionable messages.
- testConnection provides a basic health check.
- Screens wrap API calls with try/catch and user-friendly alerts.

**Section sources**
- [api.js:14-48](file://src/services/api.js#L14-L48)
- [api.js:94-105](file://src/services/api.js#L94-L105)
- [ImagePreviewScreen.js:86-96](file://src/screens/ImagePreviewScreen.js#L86-L96)