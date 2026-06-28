# Data Persistence

<cite>
**Referenced Files in This Document**
- [storage.js](file://src/services/storage.js)
- [config.js](file://src/constants/config.js)
- [HistoryScreen.js](file://src/screens/HistoryScreen.js)
- [ImagePreviewScreen.js](file://src/screens/ImagePreviewScreen.js)
- [useTheme.js](file://src/hooks/useTheme.js)
- [ThemeToggle.js](file://src/components/ThemeToggle.js)
- [api.js](file://src/services/api.js)
- [imageCompression.js](file://src/utils/imageCompression.js)
- [App.js](file://App.js)
- [colors.js](file://src/constants/colors.js)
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
8. [Security and Privacy](#security-and-privacy)
9. [Backup and Recovery](#backup-and-recovery)
10. [Troubleshooting Guide](#troubleshooting-guide)
11. [Conclusion](#conclusion)

## Introduction
This document explains the data persistence implementation for the AI Steganography Detection App. It covers AsyncStorage-backed storage for scan history and theme preferences, including data serialization, storage keys management, and data structure organization. It also documents the history management system (persistence, lifecycle, and cleanup policies), preference storage for theme settings, and outlines migration strategies, backup/recovery procedures, data integrity validation, performance optimization, and security considerations.

## Project Structure
The app organizes persistence-related logic across services, constants, screens, hooks, and utilities:
- Storage service: centralized AsyncStorage operations for history and theme
- Constants: storage keys and app configuration (including limits)
- Screens: UI that triggers persistence operations (history, preview, result)
- Hooks: theme management that persists user preference
- Utilities: image compression and metadata helpers used during persistence
- API: remote analysis that produces persisted results

```mermaid
graph TB
subgraph "UI Layer"
HS["HistoryScreen.js"]
IPS["ImagePreviewScreen.js"]
RS["ResultScreen.js"]
TT["ThemeToggle.js"]
end
subgraph "Domain Layer"
ST["storage.js"]
CFG["config.js"]
API["api.js"]
IMG["imageCompression.js"]
end
subgraph "App Runtime"
APP["App.js"]
UT["useTheme.js"]
COL["colors.js"]
end
HS --> ST
IPS --> ST
IPS --> API
IPS --> IMG
TT --> UT
UT --> ST
APP --> HS
APP --> IPS
APP --> RS
APP --> TT
APP --> UT
ST --> CFG
```

**Diagram sources**
- [HistoryScreen.js](file://src/screens/HistoryScreen.js)
- [ImagePreviewScreen.js](file://src/screens/ImagePreviewScreen.js)
- [storage.js](file://src/services/storage.js)
- [config.js](file://src/constants/config.js)
- [api.js](file://src/services/api.js)
- [imageCompression.js](file://src/utils/imageCompression.js)
- [useTheme.js](file://src/hooks/useTheme.js)
- [ThemeToggle.js](file://src/components/ThemeToggle.js)
- [App.js](file://App.js)
- [colors.js](file://src/constants/colors.js)

**Section sources**
- [storage.js](file://src/services/storage.js)
- [config.js](file://src/constants/config.js)
- [HistoryScreen.js](file://src/screens/HistoryScreen.js)
- [ImagePreviewScreen.js](file://src/screens/ImagePreviewScreen.js)
- [useTheme.js](file://src/hooks/useTheme.js)
- [ThemeToggle.js](file://src/components/ThemeToggle.js)
- [api.js](file://src/services/api.js)
- [imageCompression.js](file://src/utils/imageCompression.js)
- [App.js](file://App.js)
- [colors.js](file://src/constants/colors.js)

## Core Components
- AsyncStorage-backed storage service for:
  - Scan history: array of scan objects persisted as a JSON string
  - Theme preference: string value for theme mode
- Configuration constants define:
  - Storage keys for AsyncStorage
  - App limits (maximum history items)
  - API and image processing configuration
- Screens orchestrate persistence:
  - History screen loads and displays persisted history
  - Preview screen saves scan results after analysis
- Theme hook persists user’s theme choice

Key responsibilities:
- Serialization: JSON stringify/parse for arrays and primitives
- Keys management: centralized STORAGE_KEYS
- Lifecycle: append-on-save, limit-on-save, explicit delete/clear
- Cleanup: enforced limit and manual clear operations

**Section sources**
- [storage.js](file://src/services/storage.js)
- [config.js](file://src/constants/config.js)
- [HistoryScreen.js](file://src/screens/HistoryScreen.js)
- [ImagePreviewScreen.js](file://src/screens/ImagePreviewScreen.js)
- [useTheme.js](file://src/hooks/useTheme.js)

## Architecture Overview
The persistence architecture centers on AsyncStorage with a thin service layer. Screens trigger operations that serialize data and write to AsyncStorage. Configuration constants centralize keys and limits. The theme hook persists user preference alongside scan history.

```mermaid
sequenceDiagram
participant User as "User"
participant IPS as "ImagePreviewScreen.js"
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
ST->>AS : "setItem(HISTORY, JSON.stringify(scans))"
AS-->>ST : "ack"
ST-->>IPS : "done"
IPS-->>User : "Navigate to Result"
```

**Diagram sources**
- [ImagePreviewScreen.js](file://src/screens/ImagePreviewScreen.js)
- [api.js](file://src/services/api.js)
- [imageCompression.js](file://src/utils/imageCompression.js)
- [storage.js](file://src/services/storage.js)

## Detailed Component Analysis

### Storage Service (AsyncStorage)
Responsibilities:
- Persist scan history as a JSON array
- Enforce maximum history items
- Retrieve, delete, and clear history
- Persist and retrieve theme preference
- Clear all app data for reset/logout

Data structures:
- History: array of scan objects with fields:
  - id: unique identifier
  - imageUri: compressed image URI
  - thumbnailUri: thumbnail URI
  - prediction: classification label
  - confidence: numeric score
  - timestamp: ISO timestamp
- Theme: string value ('light' or 'dark')

Serialization:
- Arrays are serialized to JSON strings and stored under HISTORY key
- Theme preference is stored as a plain string under THEME key

Lifecycle and cleanup:
- On save: prepend new scan, trim to maximum configured length
- On delete: filter out by id and rewrite
- On clear: remove HISTORY key
- On clear-all: remove all known keys

Error handling:
- Try/catch around AsyncStorage operations
- Console logging for failures
- Throws descriptive errors for upstream handling

```mermaid
flowchart TD
Start(["saveScan(scanData)"]) --> GetExisting["getScans()"]
GetExisting --> Prepend["Prepend new scan to array"]
Prepend --> CheckLimit{"Length > MAX_HISTORY_ITEMS?"}
CheckLimit --> |Yes| Trim["Pop last element"]
CheckLimit --> |No| SkipTrim["Keep array"]
Trim --> Serialize["JSON.stringify(updatedHistory)"]
SkipTrim --> Serialize
Serialize --> Write["AsyncStorage.setItem(HISTORY, json)"]
Write --> LogSuccess["Log success"]
LogSuccess --> End(["Done"])
ErrorPaths["Catch error"] --> LogError["Log error"]
LogError --> ThrowErr["Throw descriptive error"]
```

**Diagram sources**
- [storage.js](file://src/services/storage.js)
- [config.js](file://src/constants/config.js)

**Section sources**
- [storage.js](file://src/services/storage.js)
- [config.js](file://src/constants/config.js)

### History Management System
Behavior:
- Loads all scans on screen focus
- Supports refresh control
- Provides per-item delete and global clear
- Displays scan count and empty state

Data lifecycle:
- Creation: saveScan invoked after successful analysis
- Retrieval: getScans used by HistoryScreen
- Deletion: deleteScan removes by id; clearHistory removes all
- Cleanup: automatic trimming to maximum items on save

```mermaid
sequenceDiagram
participant User as "User"
participant HS as "HistoryScreen.js"
participant ST as "storage.js"
User->>HS : "Open History"
HS->>ST : "getScans()"
ST-->>HS : "Array of scans"
HS-->>User : "Render list"
User->>HS : "Delete item"
HS->>ST : "deleteScan(id)"
ST-->>HS : "Ack"
HS->>ST : "getScans()"
ST-->>HS : "Updated array"
HS-->>User : "Re-render"
User->>HS : "Clear all"
HS->>ST : "clearHistory()"
ST-->>HS : "Ack"
HS-->>User : "Empty state"
```

**Diagram sources**
- [HistoryScreen.js](file://src/screens/HistoryScreen.js)
- [storage.js](file://src/services/storage.js)

**Section sources**
- [HistoryScreen.js](file://src/screens/HistoryScreen.js)
- [storage.js](file://src/services/storage.js)

### Preference Storage (Theme Settings)
Behavior:
- Theme preference is persisted as a string ('light' or 'dark')
- Hook loads saved theme on mount; falls back to system preference if none
- Toggle updates state and persists immediately

Integration:
- ThemeToggle component triggers toggle
- useTheme manages state and persistence
- Colors are resolved based on current theme

```mermaid
sequenceDiagram
participant User as "User"
participant TT as "ThemeToggle.js"
participant UT as "useTheme.js"
participant ST as "storage.js"
User->>TT : "Tap toggle"
TT->>UT : "toggleTheme()"
UT->>UT : "setThemeState(newTheme)"
UT->>ST : "saveTheme(theme)"
ST-->>UT : "ack"
UT-->>TT : "colors updated"
TT-->>User : "UI reflects new theme"
```

**Diagram sources**
- [ThemeToggle.js](file://src/components/ThemeToggle.js)
- [useTheme.js](file://src/hooks/useTheme.js)
- [storage.js](file://src/services/storage.js)
- [colors.js](file://src/constants/colors.js)

**Section sources**
- [ThemeToggle.js](file://src/components/ThemeToggle.js)
- [useTheme.js](file://src/hooks/useTheme.js)
- [storage.js](file://src/services/storage.js)
- [colors.js](file://src/constants/colors.js)

### Data Serialization and Storage Keys
- History: JSON array stored under HISTORY key
- Theme: plain string stored under THEME key
- Keys are centralized in STORAGE_KEYS for consistency and easy migration

```mermaid
classDiagram
class StorageService {
+saveScan(scanData)
+getScans() Array
+getScanById(id) Object|null
+deleteScan(id)
+clearHistory()
+getHistoryCount() number
+saveTheme(theme)
+getTheme() string|null
+clearAllData()
}
class Config {
+STORAGE_KEYS
+APP_CONFIG
}
StorageService --> Config : "uses keys and limits"
```

**Diagram sources**
- [storage.js](file://src/services/storage.js)
- [config.js](file://src/constants/config.js)

**Section sources**
- [storage.js](file://src/services/storage.js)
- [config.js](file://src/constants/config.js)

## Dependency Analysis
- AsyncStorage is the only external dependency for persistence
- Screens depend on storage service for CRUD operations
- Theme hook depends on storage service for persistence
- Image compression utilities support scan data preparation before persistence
- API service produces the data that gets persisted

```mermaid
graph LR
ST["storage.js"] --> AS["@react-native-async-storage/async-storage"]
ST --> CFG["config.js"]
HS["HistoryScreen.js"] --> ST
IPS["ImagePreviewScreen.js"] --> ST
IPS --> API["api.js"]
IPS --> IMG["imageCompression.js"]
UT["useTheme.js"] --> ST
TT["ThemeToggle.js"] --> UT
APP["App.js"] --> HS
APP --> IPS
APP --> RS["ResultScreen.js"]
APP --> TT
```

**Diagram sources**
- [storage.js](file://src/services/storage.js)
- [config.js](file://src/constants/config.js)
- [HistoryScreen.js](file://src/screens/HistoryScreen.js)
- [ImagePreviewScreen.js](file://src/screens/ImagePreviewScreen.js)
- [api.js](file://src/services/api.js)
- [imageCompression.js](file://src/utils/imageCompression.js)
- [useTheme.js](file://src/hooks/useTheme.js)
- [ThemeToggle.js](file://src/components/ThemeToggle.js)
- [App.js](file://App.js)

**Section sources**
- [package.json](file://package.json)
- [storage.js](file://src/services/storage.js)
- [config.js](file://src/constants/config.js)
- [HistoryScreen.js](file://src/screens/HistoryScreen.js)
- [ImagePreviewScreen.js](file://src/screens/ImagePreviewScreen.js)
- [api.js](file://src/services/api.js)
- [imageCompression.js](file://src/utils/imageCompression.js)
- [useTheme.js](file://src/hooks/useTheme.js)
- [ThemeToggle.js](file://src/components/ThemeToggle.js)
- [App.js](file://App.js)

## Performance Considerations
- Single write per save operation: saveScan reads, prepends, trims, and writes once
- JSON parse/serialize overhead: minimal for small-to-medium histories
- Memory management:
  - History is loaded on demand (HistoryScreen) and filtered in-memory
  - No batching operations are implemented; consider future batch operations if history grows large
- Network vs. storage: API calls occur before persistence; ensure offline scenarios handle gracefully
- Thumbnails: stored separately to reduce payload size in history entries

Recommendations:
- For very large histories, consider pagination or indexed access
- Debounce frequent UI refreshes when loading history
- Monitor AsyncStorage size and consider periodic maintenance if history grows substantially

[No sources needed since this section provides general guidance]

## Security and Privacy
Current implementation:
- No encryption of stored data
- History contains image URIs and metadata; thumbnails are stored locally
- Theme preference is a simple string

Security considerations:
- Sensitive data: consider encrypting sensitive fields (e.g., image URIs) if storing long-term
- Compliance: ensure compliance with applicable privacy regulations (e.g., GDPR) for user data
- Transport: API communication should use HTTPS; ensure base URL is secure
- Access: AsyncStorage is per-app; protect against device-level breaches

[No sources needed since this section provides general guidance]

## Backup and Recovery
- Manual backup: export history data by retrieving and serializing via getScans; store externally
- Recovery: restore by writing JSON back to HISTORY key
- Reset: clearAllData removes all known keys for a clean slate

Operational notes:
- History is limited by configuration; older items are trimmed automatically
- Theme preference can be backed up independently

**Section sources**
- [storage.js](file://src/services/storage.js)
- [config.js](file://src/constants/config.js)

## Troubleshooting Guide
Common issues and resolutions:
- History not loading:
  - Verify AsyncStorage availability and permissions
  - Check JSON parsing errors; ensure stored data is valid JSON
- Save failures:
  - Inspect AsyncStorage.setItem errors
  - Validate scanData shape before save
- Delete/clear failures:
  - Confirm AsyncStorage.removeItem/multiRemove operations succeed
- Theme not persisting:
  - Ensure saveTheme is called and AsyncStorage.setItem succeeds
  - Verify STORAGE_KEYS match between service and constants

Debugging techniques:
- Enable console logs around AsyncStorage operations
- Validate keys and limits in config
- Test individual operations (getScans, saveScan, deleteScan, clearHistory, saveTheme, getTheme)
- Inspect AsyncStorage contents using platform tools if available

**Section sources**
- [storage.js](file://src/services/storage.js)
- [config.js](file://src/constants/config.js)

## Conclusion
The app uses AsyncStorage for lightweight, client-side persistence of scan history and theme preferences. The storage service provides a simple, centralized interface with JSON serialization and enforced limits. The architecture cleanly separates persistence concerns from UI, enabling straightforward testing and future enhancements such as encryption, batch operations, and backup/recovery automation.

[No sources needed since this section summarizes without analyzing specific files]