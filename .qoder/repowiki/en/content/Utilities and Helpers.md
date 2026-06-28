# Utilities and Helpers

<cite>
**Referenced Files in This Document**
- [imageCompression.js](file://StegDetect/src/utils/imageCompression.js)
- [config.js](file://StegDetect/src/constants/config.js)
- [ImagePreviewScreen.js](file://StegDetect/src/screens/ImagePreviewScreen.js)
- [api.js](file://StegDetect/src/services/api.js)
- [storage.js](file://StegDetect/src/services/storage.js)
- [useImagePicker.js](file://StegDetect/src/hooks/useImagePicker.js)
- [README.md](file://StegDetect/README.md)
- [package.json](file://StegDetect/package.json)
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
This document focuses on the utility functions and helper modules that power image processing and file manipulation in the AI Steganography Detection App. It explains the image compression utility, including compression algorithms, quality settings, file size optimization, and performance considerations. It also documents utility function design patterns, parameter validation, error handling strategies, usage examples, and guidelines for extending the utility library while maintaining code consistency.

## Project Structure
The utility layer centers around a single module responsible for image compression and related helpers, complemented by configuration constants and integration points across screens, services, and hooks.

```mermaid
graph TB
subgraph "App Layer"
Home["HomeScreen"]
Preview["ImagePreviewScreen"]
Result["ResultScreen"]
History["HistoryScreen"]
end
subgraph "Services"
API["api.js"]
Storage["storage.js"]
end
subgraph "Utilities"
Utils["imageCompression.js"]
Config["config.js"]
end
subgraph "Hooks"
Picker["useImagePicker.js"]
end
Home --> Picker
Preview --> Utils
Preview --> API
Preview --> Storage
Result --> API
API --> Utils
Utils --> Config
```

**Diagram sources**
- [ImagePreviewScreen.js:1-287](file://StegDetect/src/screens/ImagePreviewScreen.js#L1-L287)
- [api.js:1-116](file://StegDetect/src/services/api.js#L1-L116)
- [storage.js:1-161](file://StegDetect/src/services/storage.js#L1-L161)
- [imageCompression.js:1-136](file://StegDetect/src/utils/imageCompression.js#L1-L136)
- [config.js:1-62](file://StegDetect/src/constants/config.js#L1-L62)
- [useImagePicker.js:1-160](file://StegDetect/src/hooks/useImagePicker.js#L1-L160)

**Section sources**
- [README.md:25-56](file://StegDetect/README.md#L25-L56)
- [package.json:1-33](file://StegDetect/package.json#L1-L33)

## Core Components
- Image compression utility: Provides asynchronous image resizing, compression, thumbnail creation, dimension extraction, file info resolution, and human-readable file size formatting.
- Configuration constants: Centralized settings for API endpoints, timeouts, maximum file size, image dimensions, compression quality, and output format.
- Integration points: Screens orchestrate compression and thumbnail creation before analysis; services consume file info for multipart uploads; storage persists scan history.

Key responsibilities:
- ImageCompression utility exports: compressImage, createThumbnail, getImageDimensions, getFileInfo, formatFileSize.
- Configuration exports: API_CONFIG, IMAGE_CONFIG, STORAGE_KEYS, APP_CONFIG.

**Section sources**
- [imageCompression.js:1-136](file://StegDetect/src/utils/imageCompression.js#L1-L136)
- [config.js:1-62](file://StegDetect/src/constants/config.js#L1-L62)

## Architecture Overview
The image processing pipeline integrates with the preview screen, API service, and storage service. The flow ensures images are resized and compressed before upload, thumbnails are generated for history, and file metadata is derived for API requests.

```mermaid
sequenceDiagram
participant User as "User"
participant Preview as "ImagePreviewScreen"
participant Utils as "imageCompression.js"
participant API as "api.js"
participant Storage as "storage.js"
User->>Preview : "Tap Analyze"
Preview->>Utils : "compressImage(imageUri)"
Utils-->>Preview : "compressedUri"
Preview->>Utils : "createThumbnail(imageUri)"
Utils-->>Preview : "thumbnailUri"
Preview->>API : "analyzeImage(compressedUri)"
API->>Utils : "getFileInfo(compressedUri)"
Utils-->>API : "{uri,name,type}"
API-->>Preview : "{prediction,confidence}"
Preview->>Storage : "saveScan({imageUri,thumbnailUri,prediction,confidence,...})"
Storage-->>Preview : "success"
Preview-->>User : "Navigate to ResultScreen"
```

**Diagram sources**
- [ImagePreviewScreen.js:53-96](file://StegDetect/src/screens/ImagePreviewScreen.js#L53-L96)
- [imageCompression.js:9-33](file://StegDetect/src/utils/imageCompression.js#L9-L33)
- [api.js:55-88](file://StegDetect/src/services/api.js#L55-L88)
- [storage.js:15-39](file://StegDetect/src/services/storage.js#L15-L39)

## Detailed Component Analysis

### Image Compression Utility
The utility module encapsulates image manipulation and file metadata helpers. It uses the Expo Image Manipulator for resizing and compression, and provides auxiliary functions for file info and size formatting.

- compressImage(imageUri): Resizes to configured maximum dimensions and applies configured compression quality, returning a JPEG URI.
- createThumbnail(imageUri): Produces a square thumbnail sized according to configuration, with a fixed compression factor.
- getImageDimensions(imageUri): Retrieves width and height by performing a no-op manipulation with JPEG format.
- getFileInfo(imageUri): Infers MIME type from file extension and returns a normalized file info object.
- formatFileSize(bytes): Converts byte counts to human-readable units (B, KB, MB, GB).

Design patterns and validation:
- Async error handling: Each function wraps operations in try/catch blocks and logs errors. On failure, compressImage and createThumbnail return the original URI; getImageDimensions returns zeroed dimensions; getFileInfo returns defaults; formatFileSize handles zero input safely.
- Parameter assumptions: Functions expect a valid image URI string; getFileInfo derives type from extension; formatFileSize expects numeric bytes.
- Side effects: Uses external library for image manipulation; relies on configuration constants for behavior.

Performance considerations:
- Compression quality: IMAGE_CONFIG.COMPRESS_QUALITY balances file size and fidelity.
- Resize limits: IMAGE_CONFIG.MAX_WIDTH/MAX_HEIGHT constrain memory and upload bandwidth.
- Thumbnail size: IMAGE_CONFIG.THUMBNAIL_SIZE controls history list performance.
- Format choice: JPEG output reduces file size for uploads.

Integration examples:
- ImagePreviewScreen orchestrates compression and thumbnail creation prior to analysis.
- api.js consumes getFileInfo to construct multipart form data for the backend.

**Section sources**
- [imageCompression.js:9-33](file://StegDetect/src/utils/imageCompression.js#L9-L33)
- [imageCompression.js:40-63](file://StegDetect/src/utils/imageCompression.js#L40-L63)
- [imageCompression.js:70-86](file://StegDetect/src/utils/imageCompression.js#L70-L86)
- [imageCompression.js:93-120](file://StegDetect/src/utils/imageCompression.js#L93-L120)
- [imageCompression.js:127-135](file://StegDetect/src/utils/imageCompression.js#L127-L135)
- [ImagePreviewScreen.js:59-63](file://StegDetect/src/screens/ImagePreviewScreen.js#L59-L63)
- [api.js:58-66](file://StegDetect/src/services/api.js#L58-L66)
- [config.js:22-36](file://StegDetect/src/constants/config.js#L22-L36)

### Configuration Constants
Centralized configuration governs API behavior, image processing, storage limits, and animation durations.

- API_CONFIG: Base URL, endpoints, timeout, and maximum file size.
- IMAGE_CONFIG: Max width/height, compression quality, output format, and thumbnail size.
- STORAGE_KEYS: Keys for AsyncStorage namespaces.
- APP_CONFIG: Limits and app metadata.
- ANIMATION: Duration presets.

Usage:
- IMAGE_CONFIG feeds imageCompression utility behavior.
- API_CONFIG drives axios client and request construction.

**Section sources**
- [config.js:4-20](file://StegDetect/src/constants/config.js#L4-L20)
- [config.js:22-36](file://StegDetect/src/constants/config.js#L22-L36)
- [config.js:38-42](file://StegDetect/src/constants/config.js#L38-L42)
- [config.js:44-54](file://StegDetect/src/constants/config.js#L44-L54)
- [config.js:56-61](file://StegDetect/src/constants/config.js#L56-L61)
- [README.md:167-186](file://StegDetect/README.md#L167-L186)

### Integration Patterns Across Components
- ImagePreviewScreen: Calls compressImage and createThumbnail before invoking analyzeImage. Uses getImageDimensions for display and formatFileSize for UX.
- api.js: Uses getFileInfo to attach proper file metadata to multipart requests.
- storage.js: Persists scan results with URIs produced by compression.

**Section sources**
- [ImagePreviewScreen.js:38-51](file://StegDetect/src/screens/ImagePreviewScreen.js#L38-L51)
- [ImagePreviewScreen.js:59-78](file://StegDetect/src/screens/ImagePreviewScreen.js#L59-L78)
- [api.js:55-88](file://StegDetect/src/services/api.js#L55-L88)
- [storage.js:15-39](file://StegDetect/src/services/storage.js#L15-L39)

### Class Diagram of Utility Functions
```mermaid
classDiagram
class ImageCompression {
+compressImage(imageUri) Promise<string>
+createThumbnail(imageUri) Promise<string>
+getImageDimensions(imageUri) Promise<object>
+getFileInfo(imageUri) Promise<object>
+formatFileSize(bytes) string
}
class API {
+analyzeImage(imageUri) Promise<object>
+testConnection() Promise<boolean>
+updateBaseUrl(newBaseUrl) void
}
class Storage {
+saveScan(scanData) Promise<void>
+getScans() Promise<Array>
+getScanById(id) Promise<object|null>
+deleteScan(id) Promise<void>
+clearHistory() Promise<void>
+getHistoryCount() Promise<number>
+saveTheme(theme) Promise<void>
+getTheme() Promise<string|null>
+clearAllData() Promise<void>
}
API --> ImageCompression : "uses getFileInfo"
Storage --> API : "persists results"
```

**Diagram sources**
- [imageCompression.js:9-135](file://StegDetect/src/utils/imageCompression.js#L9-L135)
- [api.js:55-113](file://StegDetect/src/services/api.js#L55-L113)
- [storage.js:15-160](file://StegDetect/src/services/storage.js#L15-L160)

## Dependency Analysis
External dependencies and internal relationships:
- Expo Image Manipulator: Provides resize and compression capabilities used by imageCompression.
- Axios: Used by api.js for HTTP requests and interceptors for logging and error handling.
- AsyncStorage: Used by storage.js for persistent history and preferences.
- Expo Image Picker and Camera: Used by useImagePicker.js for selecting and capturing images.

```mermaid
graph LR
Utils["imageCompression.js"] --> ExpoIM["expo-image-manipulator"]
API["api.js"] --> Axios["axios"]
API --> Utils
Storage["storage.js"] --> AsyncStorage["@react-native-async-storage/async-storage"]
Picker["useImagePicker.js"] --> ExpoIP["expo-image-picker"]
Picker --> ExpoCam["expo-camera"]
Preview["ImagePreviewScreen.js"] --> Utils
Preview --> API
Preview --> Storage
```

**Diagram sources**
- [package.json:11-26](file://StegDetect/package.json#L11-L26)
- [imageCompression.js:1-2](file://StegDetect/src/utils/imageCompression.js#L1-L2)
- [api.js:1-2](file://StegDetect/src/services/api.js#L1-L2)
- [storage.js:1-2](file://StegDetect/src/services/storage.js#L1-L2)
- [useImagePicker.js:3-3](file://StegDetect/src/hooks/useImagePicker.js#L3-L3)
- [ImagePreviewScreen.js:14-16](file://StegDetect/src/screens/ImagePreviewScreen.js#L14-L16)

**Section sources**
- [package.json:11-26](file://StegDetect/package.json#L11-L26)

## Performance Considerations
- Compression quality: IMAGE_CONFIG.COMPRESS_QUALITY controls CPU cost versus file size. Lower values reduce quality and size; higher values increase fidelity and upload time.
- Resize limits: IMAGE_CONFIG.MAX_WIDTH/MAX_HEIGHT reduce memory footprint and upload bandwidth. Larger dimensions increase processing time and risk of timeouts.
- Thumbnail generation: THUMBNAIL_SIZE impacts history rendering performance. Smaller thumbnails reduce memory usage in lists.
- Asynchronous processing: All image operations are async; ensure UI remains responsive by offloading work to background threads.
- Network timeouts: API_CONFIG.TIMEOUT prevents hanging requests; tune based on device/network conditions.
- File size limits: API_CONFIG.MAX_FILE_SIZE enforces server-side constraints; consider pre-checking file sizes before compression to avoid unnecessary work.

[No sources needed since this section provides general guidance]

## Troubleshooting Guide
Common issues and resolutions:
- Compression failures: compressImage and createThumbnail return the original URI on error. Verify image URI validity and device storage availability.
- Dimension retrieval failures: getImageDimensions returns zeroed values on error; confirm image accessibility and format support.
- File info inference: getFileInfo defaults to JPEG if extension is unrecognized; ensure consistent naming conventions.
- API errors: api.js interceptors normalize server and network errors; inspect logged messages and error.response.data for details.
- Storage errors: storage.js throws descriptive errors on failures; ensure AsyncStorage is initialized and accessible.

**Section sources**
- [imageCompression.js:28-32](file://StegDetect/src/utils/imageCompression.js#L28-L32)
- [imageCompression.js:59-62](file://StegDetect/src/utils/imageCompression.js#L59-L62)
- [imageCompression.js:82-85](file://StegDetect/src/utils/imageCompression.js#L82-L85)
- [api.js:35-47](file://StegDetect/src/services/api.js#L35-L47)
- [storage.js:35-38](file://StegDetect/src/services/storage.js#L35-L38)
- [storage.js:86-90](file://StegDetect/src/services/storage.js#L86-L90)
- [storage.js:100-104](file://StegDetect/src/services/storage.js#L100-L104)
- [storage.js:156-160](file://StegDetect/src/services/storage.js#L156-L160)

## Conclusion
The utility and helper modules provide a focused, robust foundation for image preprocessing and file metadata handling. By centralizing configuration, enforcing error-safe patterns, and integrating seamlessly with screens and services, the system achieves predictable performance and maintainable code. Extending the utility library should adhere to consistent error handling, configuration-driven behavior, and clear separation of concerns.

[No sources needed since this section summarizes without analyzing specific files]

## Appendices

### Usage Examples and Integration Guidelines
- Pre-upload compression: Use compressImage in the preview flow to reduce upload size and improve responsiveness.
- Thumbnail generation: Use createThumbnail to render compact history entries efficiently.
- Metadata preparation: Use getFileInfo to construct multipart form data for the backend.
- Dimension display: Use getImageDimensions to present image details in the preview screen.
- Human-readable sizes: Use formatFileSize to present file sizes in UI.

Guidelines for extending the utility library:
- Keep functions pure where possible; isolate side effects (external library calls).
- Centralize configuration in config.js; avoid hardcoding values.
- Maintain consistent error handling: log, return safe defaults, and surface actionable errors.
- Add unit tests for critical paths (e.g., formatFileSize, getFileInfo).
- Document exported functions with parameter types and return values.
- Ensure cross-platform compatibility by verifying behavior on iOS and Android.

**Section sources**
- [ImagePreviewScreen.js:59-78](file://StegDetect/src/screens/ImagePreviewScreen.js#L59-L78)
- [api.js:58-66](file://StegDetect/src/services/api.js#L58-L66)
- [imageCompression.js:127-135](file://StegDetect/src/utils/imageCompression.js#L127-L135)
- [config.js:22-36](file://StegDetect/src/constants/config.js#L22-L36)