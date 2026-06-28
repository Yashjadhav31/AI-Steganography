# Storage Management Service

<cite>
**Referenced Files in This Document**
- [storage.js](file://StegDetect/src/services/storage.js)
- [config.js](file://StegDetect/src/constants/config.js)
- [useTheme.js](file://StegDetect/src/hooks/useTheme.js)
- [HistoryScreen.js](file://StegDetect/src/screens/HistoryScreen.js)
- [HistoryItem.js](file://StegDetect/src/components/HistoryItem.js)
- [ImagePreviewScreen.js](file://StegDetect/src/screens/ImagePreviewScreen.js)
- [ResultScreen.js](file://StegDetect/src/screens/ResultScreen.js)
- [api.js](file://StegDetect/src/services/api.js)
- [imageCompression.js](file://StegDetect/src/utils/imageCompression.js)
- [App.js](file://StegDetect/App.js)
- [colors.js](file://StegDetect/src/constants/colors.js)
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
This document describes the storage management service built on AsyncStorage for local data persistence in the StegDetect application. It covers scan history storage, theme preference persistence, data serialization/deserialization patterns, storage key management, data structure definitions, CRUD operations for scan history items, backup/recovery mechanisms, cleanup policies, quota management, error handling, migration strategies, performance optimization, privacy considerations, and cleanup procedures.

## Project Structure
The storage service is implemented as a dedicated module with clear separation of concerns:
- Storage service: centralized AsyncStorage operations for scan history and theme preferences
- Configuration: storage keys and application limits
- Screens and components: UI integration points that trigger storage operations
- Utilities: image compression and thumbnail creation used during scan history entries
- API service: orchestrates image analysis and passes results to storage

```mermaid
graph TB
subgraph "UI Layer"
HS["HistoryScreen"]
IPS["ImagePreviewScreen"]
RS["ResultScreen"]
HI["HistoryItem"]
end
subgraph "Services"
ST["storage.js"]
API["api.js"]
IMG["imageCompression.js"]
end
subgraph "Config"
CFG["config.js"]
COL["colors.js"]
end
subgraph "Persistence"
AS["AsyncStorage"]
end
HS --> ST
IPS --> ST
IPS --> API
IPS --> IMG
RS --> ST
ST --> AS
CFG --> ST
CFG --> API
COL --> HS
COL --> IPS
COL --> RS
```

**Diagram sources**
- [storage.js:1-161](file://StegDetect/src/services/storage.js#L1-L161)
- [config.js:1-62](file://StegDetect/src/constants/config.js#L1-L62)
- [ImagePreviewScreen.js:1-287](file://StegDetect/src/screens/ImagePreviewScreen.js#L1-L287)
- [HistoryScreen.js:1-257](file://StegDetect/src/screens/HistoryScreen.js#L1-L257)
- [HistoryItem.js:1-138](file://StegDetect/src/components/HistoryItem.js#L1-L138)
- [ResultScreen.js:1-197](file://StegDetect/src/screens/ResultScreen.js#L1-L197)
- [api.js:1-116](file://StegDetect/src/services/api.js#L1-L116)
- [imageCompression.js:1-136](file://StegDetect/src/utils/imageCompression.js#L1-L136)
- [colors.js:1-93](file://StegDetect/src/constants/colors.js#L1-L93)

**Section sources**
- [storage.js:1-161](file://StegDetect/src/services/storage.js#L1-L161)
- [config.js:1-62](file://StegDetect/src/constants/config.js#L1-L62)
- [package.json:11-26](file://StegDetect/package.json#L11-L26)

## Core Components
- Storage service: provides CRUD operations for scan history and theme preferences, plus data cleanup and bulk removal
- Configuration: defines storage keys, application limits, and constants
- Theme hook: loads/saves theme preferences via storage
- Screens: integrate storage for displaying and managing scan history
- Utilities: image compression and thumbnails used when creating scan history entries
- API service: returns analysis results consumed by storage

Key responsibilities:
- Persist scan history with image URIs, predictions, confidence scores, and timestamps
- Persist theme preferences
- Enforce storage quotas and cleanup policies
- Provide robust error handling and recovery strategies

**Section sources**
- [storage.js:15-161](file://StegDetect/src/services/storage.js#L15-L161)
- [config.js:38-54](file://StegDetect/src/constants/config.js#L38-L54)
- [useTheme.js:16-79](file://StegDetect/src/hooks/useTheme.js#L16-L79)

## Architecture Overview
The storage architecture centers around AsyncStorage with JSON serialization for structured data. The service exposes typed functions for:
- Saving scans with automatic history length limiting
- Retrieving scans and individual items
- Deleting specific scans or clearing all history
- Managing theme preferences
- Bulk data cleanup

```mermaid
sequenceDiagram
participant User as "User"
participant IPS as "ImagePreviewScreen"
participant API as "api.js"
participant IMG as "imageCompression.js"
participant ST as "storage.js"
participant AS as "AsyncStorage"
User->>IPS : "Tap Analyze"
IPS->>IMG : "compressImage(imageUri)"
IMG-->>IPS : "compressedUri"
IPS->>IMG : "createThumbnail(imageUri)"
IMG-->>IPS : "thumbnailUri"
IPS->>API : "analyzeImage(compressedUri)"
API-->>IPS : "{prediction, confidence}"
IPS->>ST : "saveScan({id, imageUri, thumbnailUri, prediction, confidence, timestamp})"
ST->>AS : "setItem(HISTORY, JSON.stringify(updatedHistory))"
AS-->>ST : "success"
ST-->>IPS : "void"
IPS-->>User : "Navigate to ResultScreen"
```

**Diagram sources**
- [ImagePreviewScreen.js:53-96](file://StegDetect/src/screens/ImagePreviewScreen.js#L53-L96)
- [api.js:55-88](file://StegDetect/src/services/api.js#L55-L88)
- [imageCompression.js:9-63](file://StegDetect/src/utils/imageCompression.js#L9-L63)
- [storage.js:15-39](file://StegDetect/src/services/storage.js#L15-L39)

## Detailed Component Analysis

### Storage Service (AsyncStorage)
The storage service encapsulates all AsyncStorage interactions with JSON serialization and deserialization. It manages two primary domains:
- Scan history: ordered list of scan records with enforced limits
- Theme preferences: persisted user choice

Data structures:
- Scan record: object with id, imageUri, thumbnailUri, prediction, confidence, timestamp
- Theme preference: string literal 'light' or 'dark'

CRUD operations:
- Save scan: fetch existing history, prepend new item, enforce limit, persist
- Get scans: retrieve and parse JSON
- Get scan by ID: filter existing scans
- Delete scan: filter out by ID and persist
- Clear history: remove key
- Save theme: persist theme string
- Get theme: retrieve theme string
- Clear all data: remove all configured keys

```mermaid
flowchart TD
Start(["saveScan(scanData)"]) --> GetExisting["getScans()"]
GetExisting --> Prepend["Prepend new scan to array"]
Prepend --> LimitCheck{"Length > MAX_HISTORY_ITEMS?"}
LimitCheck --> |Yes| Trim["Pop last element"]
LimitCheck --> |No| Serialize["JSON.stringify(updatedHistory)"]
Trim --> Serialize
Serialize --> SetItem["AsyncStorage.setItem(HISTORY, serialized)"]
SetItem --> Log["Log success"]
Log --> End(["Done"])
```

**Diagram sources**
- [storage.js:15-39](file://StegDetect/src/services/storage.js#L15-L39)
- [config.js:45-47](file://StegDetect/src/constants/config.js#L45-L47)

**Section sources**
- [storage.js:15-161](file://StegDetect/src/services/storage.js#L15-L161)
- [config.js:38-54](file://StegDetect/src/constants/config.js#L38-L54)

### Configuration and Keys
Storage keys and application limits are centralized:
- STORAGE_KEYS: HISTORY, THEME
- APP_CONFIG: MAX_HISTORY_ITEMS
- API_CONFIG: BASE_URL, ENDPOINTS, TIMEOUT, MAX_FILE_SIZE
- IMAGE_CONFIG: compression and thumbnail parameters

These constants ensure consistent key management and configurable limits.

**Section sources**
- [config.js:38-54](file://StegDetect/src/constants/config.js#L38-L54)

### Theme Preference Persistence
Theme preferences are loaded on app startup and saved when toggled. The hook:
- Reads theme from storage on mount
- Falls back to system preference if none stored
- Saves theme changes to storage
- Exposes theme state and toggle function

```mermaid
sequenceDiagram
participant App as "App"
participant Hook as "useTheme"
participant ST as "storage.js"
participant AS as "AsyncStorage"
App->>Hook : "Initialize theme"
Hook->>ST : "getTheme()"
ST->>AS : "getItem(THEME)"
AS-->>ST : "theme string or null"
ST-->>Hook : "theme or null"
Hook->>Hook : "Set state (fallback to system)"
Hook->>ST : "saveTheme(theme)"
ST->>AS : "setItem(THEME, theme)"
AS-->>ST : "success"
ST-->>Hook : "void"
```

**Diagram sources**
- [useTheme.js:25-44](file://StegDetect/src/hooks/useTheme.js#L25-L44)
- [useTheme.js:47-54](file://StegDetect/src/hooks/useTheme.js#L47-L54)
- [storage.js:125-145](file://StegDetect/src/services/storage.js#L125-L145)

**Section sources**
- [useTheme.js:16-79](file://StegDetect/src/hooks/useTheme.js#L16-L79)
- [storage.js:125-145](file://StegDetect/src/services/storage.js#L125-L145)

### Scan History Storage Integration
The ImagePreviewScreen coordinates image compression, thumbnail creation, API analysis, and storage:
- Compress image before upload
- Create thumbnail for history display
- Call analyzeImage to get prediction and confidence
- Build scan record with id, URIs, prediction, confidence, timestamp
- Save to history and navigate to ResultScreen

```mermaid
sequenceDiagram
participant IPS as "ImagePreviewScreen"
participant IMG as "imageCompression.js"
participant API as "api.js"
participant ST as "storage.js"
IPS->>IMG : "compressImage(imageUri)"
IMG-->>IPS : "compressedUri"
IPS->>IMG : "createThumbnail(imageUri)"
IMG-->>IPS : "thumbnailUri"
IPS->>API : "analyzeImage(compressedUri)"
API-->>IPS : "{prediction, confidence}"
IPS->>ST : "saveScan(scanData)"
ST-->>IPS : "void"
IPS-->>IPS : "Navigate to ResultScreen"
```

**Diagram sources**
- [ImagePreviewScreen.js:53-96](file://StegDetect/src/screens/ImagePreviewScreen.js#L53-L96)
- [imageCompression.js:9-63](file://StegDetect/src/utils/imageCompression.js#L9-L63)
- [api.js:55-88](file://StegDetect/src/services/api.js#L55-L88)
- [storage.js:15-39](file://StegDetect/src/services/storage.js#L15-L39)

**Section sources**
- [ImagePreviewScreen.js:53-96](file://StegDetect/src/screens/ImagePreviewScreen.js#L53-L96)
- [imageCompression.js:9-63](file://StegDetect/src/utils/imageCompression.js#L9-L63)
- [api.js:55-88](file://StegDetect/src/services/api.js#L55-L88)
- [storage.js:15-39](file://StegDetect/src/services/storage.js#L15-L39)

### History Screen and Items
The HistoryScreen displays scan history with:
- Pull-to-refresh support
- Clear history confirmation
- Individual scan deletion confirmation
- Navigation to ResultScreen on item press

HistoryItem renders:
- Thumbnail (or fallback to original imageUri)
- Prediction badge (Stego/Normal)
- Confidence percentage
- Formatted timestamp

```mermaid
classDiagram
class HistoryScreen {
+loadScans()
+onRefresh()
+handleClearHistory()
+handleDeleteScan(scan)
+handleScanPress(scan)
}
class HistoryItem {
+render()
}
class storage_js {
+getScans()
+deleteScan(id)
+clearHistory()
}
HistoryScreen --> storage_js : "uses"
HistoryScreen --> HistoryItem : "renders"
```

**Diagram sources**
- [HistoryScreen.js:23-200](file://StegDetect/src/screens/HistoryScreen.js#L23-L200)
- [HistoryItem.js:18-86](file://StegDetect/src/components/HistoryItem.js#L18-L86)
- [storage.js:45-104](file://StegDetect/src/services/storage.js#L45-L104)

**Section sources**
- [HistoryScreen.js:23-200](file://StegDetect/src/screens/HistoryScreen.js#L23-L200)
- [HistoryItem.js:18-86](file://StegDetect/src/components/HistoryItem.js#L18-L86)
- [storage.js:45-104](file://StegDetect/src/services/storage.js#L45-L104)

### Data Serialization and Deserialization Patterns
- JSON serialization for arrays of scan records
- String serialization for theme preferences
- Robust error handling with try/catch blocks
- Graceful fallbacks when parsing fails (empty array for scans, null for theme)

Complexity considerations:
- Linear time for getScans O(n) due to array parsing
- O(n) for getScanById due to linear search
- O(n) for deleteScan due to filtering
- Space complexity proportional to number of stored scans

**Section sources**
- [storage.js:45-104](file://StegDetect/src/services/storage.js#L45-L104)

### Backup and Recovery Mechanisms
- Single-key storage for each domain (HISTORY, THEME)
- Bulk removal via clearAllData for complete reset
- No built-in export/import features; recovery relies on AsyncStorage keys

Recovery flow:
- If HISTORY is missing, getScans returns empty array
- If THEME is missing, theme falls back to system preference
- clearAllData removes all keys defined in STORAGE_KEYS

**Section sources**
- [storage.js:96-161](file://StegDetect/src/services/storage.js#L96-L161)
- [config.js:38-42](file://StegDetect/src/constants/config.js#L38-L42)

### Data Cleanup Policies and Storage Quota Management
- Automatic trimming to APP_CONFIG.MAX_HISTORY_ITEMS (default 50)
- Manual clearHistory for immediate cleanup
- clearAllData for complete reset
- No explicit AsyncStorage quota monitoring

Quota considerations:
- AsyncStorage is device-backed; capacity varies by platform
- Large scan histories increase JSON payload size and parsing time
- Thumbnails reduce memory footprint compared to full-size images

**Section sources**
- [storage.js:23-26](file://StegDetect/src/services/storage.js#L23-L26)
- [config.js:45-47](file://StegDetect/src/constants/config.js#L45-L47)
- [storage.js:96-104](file://StegDetect/src/services/storage.js#L96-L104)

### Practical Examples
Example scan record fields:
- id: unique identifier (e.g., timestamp string)
- imageUri: compressed image URI for analysis
- thumbnailUri: thumbnail URI for history display
- prediction: "Normal Image" or "Stego Image"
- confidence: numeric score between 0 and 1
- timestamp: ISO string for ordering and display

Usage in screens:
- ImagePreviewScreen builds scanData and calls saveScan
- HistoryScreen displays scanData via HistoryItem
- ResultScreen receives imageUri and result for sharing and display

**Section sources**
- [ImagePreviewScreen.js:69-78](file://StegDetect/src/screens/ImagePreviewScreen.js#L69-L78)
- [HistoryItem.js:18-86](file://StegDetect/src/components/HistoryItem.js#L18-L86)
- [ResultScreen.js:23-35](file://StegDetect/src/screens/ResultScreen.js#L23-L35)

### Error Handling for Storage Failures
- Try/catch around AsyncStorage operations
- Logging errors to console
- Throwing descriptive errors for upstream handling
- Graceful fallbacks (empty arrays, null values)

Common failure scenarios:
- AsyncStorage unavailable or corrupted
- JSON parsing errors
- Network/API errors (indirectly affecting storage flow)

**Section sources**
- [storage.js:35-38](file://StegDetect/src/services/storage.js#L35-L38)
- [storage.js:49-52](file://StegDetect/src/services/storage.js#L49-L52)
- [storage.js:86-89](file://StegDetect/src/services/storage.js#L86-L89)
- [storage.js:100-103](file://StegDetect/src/services/storage.js#L100-L103)
- [storage.js:128-131](file://StegDetect/src/services/storage.js#L128-L131)
- [storage.js:141-144](file://StegDetect/src/services/storage.js#L141-L144)

### Migration Strategies for Data Format Changes
- Current format: array of scan objects
- Recommended migration approach:
  - On load, detect legacy format (e.g., single object vs array)
  - Transform legacy to current format
  - Persist transformed data
  - Remove legacy key after successful migration
- Versioning: APP_CONFIG.VERSION can be used to trigger migrations

Migration flow:
```mermaid
flowchart TD
Load(["Load HISTORY"]) --> Parse["Parse JSON"]
Parse --> LegacyCheck{"Legacy format?"}
LegacyCheck --> |Yes| Transform["Transform to array"]
LegacyCheck --> |No| UseCurrent["Use current format"]
Transform --> Persist["Persist migrated data"]
UseCurrent --> Done(["Done"])
Persist --> Done
```

[No sources needed since this diagram shows conceptual workflow, not actual code structure]

### Performance Optimization Techniques for Large Datasets
- History trimming: enforce MAX_HISTORY_ITEMS to cap growth
- Lazy loading: HistoryScreen uses FlatList for efficient rendering
- Thumbnail usage: smaller image URIs for history display
- Compression: reduce image size before upload and storage
- Batch operations: multiRemove for clearAllData

[No sources needed since this section provides general guidance]

### Data Privacy Considerations, Encryption Options, and Cleanup Procedures
Privacy considerations:
- Store minimal data: only URIs and metadata
- Avoid sensitive data in scan records
- Respect user consent for history retention

Encryption options:
- AsyncStorage is not encrypted by default
- Consider platform-specific secure storage for sensitive data
- For compliance, implement encryption at application level before AsyncStorage

Cleanup procedures:
- Regular trimming via MAX_HISTORY_ITEMS
- Manual clearHistory and clearAllData
- Periodic review of stored URIs for expired content

[No sources needed since this section provides general guidance]

## Dependency Analysis
The storage service depends on AsyncStorage and configuration constants. UI components depend on storage for data persistence and retrieval.

```mermaid
graph LR
ST["storage.js"] --> AS["@react-native-async-storage/async-storage"]
ST --> CFG["config.js"]
ST --> API["api.js"]
ST --> IMG["imageCompression.js"]
HS["HistoryScreen.js"] --> ST
IPS["ImagePreviewScreen.js"] --> ST
RS["ResultScreen.js"] --> ST
UT["useTheme.js"] --> ST
CFG --> ST
CFG --> API
COL["colors.js"] --> HS
COL --> IPS
COL --> RS
```

**Diagram sources**
- [storage.js:1-2](file://StegDetect/src/services/storage.js#L1-L2)
- [config.js:1-2](file://StegDetect/src/constants/config.js#L1-L2)
- [ImagePreviewScreen.js:14-16](file://StegDetect/src/screens/ImagePreviewScreen.js#L14-L16)
- [HistoryScreen.js:14](file://StegDetect/src/screens/HistoryScreen.js#L14)
- [ResultScreen.js:11](file://StegDetect/src/screens/ResultScreen.js#L11)
- [useTheme.js:4](file://StegDetect/src/hooks/useTheme.js#L4)

**Section sources**
- [storage.js:1-2](file://StegDetect/src/services/storage.js#L1-L2)
- [package.json:11-26](file://StegDetect/package.json#L11-L26)

## Performance Considerations
- History size: controlled by MAX_HISTORY_ITEMS to prevent excessive JSON payloads
- Rendering: FlatList in HistoryScreen minimizes re-renders
- Thumbnails: smaller URIs reduce memory usage in lists
- Compression: reduces network and storage overhead
- Error boundaries: try/catch prevents cascading failures

[No sources needed since this section provides general guidance]

## Troubleshooting Guide
Common issues and resolutions:
- Storage unavailable: check AsyncStorage availability and permissions
- JSON parse errors: verify data integrity and migration status
- Empty history: confirm saveScan was called and AsyncStorage keys are correct
- Theme not persisting: verify saveTheme/getTheme calls and STORAGE_KEYS

Debugging tips:
- Enable console logs for storage operations
- Verify AsyncStorage keys match STORAGE_KEYS
- Check APP_CONFIG limits for unexpected truncation

**Section sources**
- [storage.js:35-38](file://StegDetect/src/services/storage.js#L35-L38)
- [storage.js:49-52](file://StegDetect/src/services/storage.js#L49-L52)
- [config.js:38-42](file://StegDetect/src/constants/config.js#L38-L42)

## Conclusion
The storage management service provides a robust, modular solution for local persistence using AsyncStorage. It cleanly separates concerns between UI integration, storage operations, and configuration, while offering clear patterns for data serialization, error handling, and cleanup. The design supports scalability through configurable limits and offers room for future enhancements such as export/import and encryption.

## Appendices
- Storage keys: HISTORY, THEME
- Application limits: MAX_HISTORY_ITEMS
- Dependencies: AsyncStorage, axios, expo-image-manipulator

**Section sources**
- [config.js:38-54](file://StegDetect/src/constants/config.js#L38-L54)
- [package.json:11-26](file://StegDetect/package.json#L11-L26)