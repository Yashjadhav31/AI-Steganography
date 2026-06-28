# Image Preview Screen

<cite>
**Referenced Files in This Document**
- [ImagePreviewScreen.js](file://StegDetect/src/screens/ImagePreviewScreen.js)
- [imageCompression.js](file://StegDetect/src/utils/imageCompression.js)
- [Button.js](file://StegDetect/src/components/Button.js)
- [HomeScreen.js](file://StegDetect/src/screens/HomeScreen.js)
- [ResultScreen.js](file://StegDetect/src/screens/ResultScreen.js)
- [api.js](file://StegDetect/src/services/api.js)
- [storage.js](file://StegDetect/src/services/storage.js)
- [config.js](file://StegDetect/src/constants/config.js)
- [App.js](file://StegDetect/App.js)
- [HistoryScreen.js](file://StegDetect/src/screens/HistoryScreen.js)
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

The ImagePreviewScreen component serves as a crucial confirmation interface in the StegDetect application, displaying selected images for user verification before AI-powered steganography analysis. This screen bridges the gap between image selection and analysis, providing users with a comprehensive preview of their chosen image along with essential metadata and confirmation controls.

The component implements a sophisticated workflow that includes image validation, responsive display, compression preparation, and seamless navigation to subsequent screens. It integrates deeply with the application's state management system while maintaining clean separation of concerns through its modular architecture.

## Project Structure

The ImagePreviewScreen is part of the navigation stack managed by the main App component, positioned between the HomeScreen and ResultScreen in the application flow. The screen leverages several utility modules and service integrations to provide a robust image analysis experience.

```mermaid
graph TB
subgraph "Navigation Stack"
Home[HomeScreen]
Preview[ImagePreviewScreen]
Result[ResultScreen]
History[HistoryScreen]
end
subgraph "Utility Layer"
Button[Button Component]
ImageUtils[imageCompression Utilities]
Config[Configuration Constants]
end
subgraph "Service Layer"
API[API Service]
Storage[Storage Service]
end
Home --> Preview
Preview --> Result
Preview --> History
Preview --> Button
Preview --> ImageUtils
Preview --> API
Preview --> Storage
ImageUtils --> Config
```

**Diagram sources**
- [App.js:54-98](file://StegDetect/App.js#L54-L98)
- [ImagePreviewScreen.js:12-19](file://StegDetect/src/screens/ImagePreviewScreen.js#L12-L19)

**Section sources**
- [App.js:54-98](file://StegDetect/App.js#L54-L98)
- [ImagePreviewScreen.js:28-200](file://StegDetect/src/screens/ImagePreviewScreen.js#L28-L200)

## Core Components

The ImagePreviewScreen orchestrates several key components to deliver a comprehensive image preview experience:

### State Management Architecture

The screen maintains three primary state variables that govern its behavior and user interface:

- **Navigation Parameters**: Extracted from route.params, specifically the `imageUri` parameter containing the selected image's URI
- **Analysis State**: Tracks the `isAnalyzing` flag to manage loading states and user interaction during processing
- **Image Information**: Maintains `imageInfo` state with dimensions and formatted size for display

### Image Rendering Implementation

The component implements responsive image display through dynamic sizing calculations and optimized rendering:

- **Dynamic Height Calculation**: Uses `screenWidth - 40` pixels for optimal display across different device sizes
- **Aspect Ratio Preservation**: Implements `resizeMode="contain"` to prevent image distortion
- **Background Optimization**: Applies black background to enhance visibility of transparent images

### Preview Controls and User Workflow

The screen provides intuitive controls for user decision-making:

- **Primary Action**: Analyze Image button triggers the complete analysis pipeline
- **Secondary Action**: Choose Different Image button enables users to return to selection
- **Loading States**: Comprehensive loading indicators during compression and analysis operations

**Section sources**
- [ImagePreviewScreen.js:28-51](file://StegDetect/src/screens/ImagePreviewScreen.js#L28-L51)
- [ImagePreviewScreen.js:139-145](file://StegDetect/src/screens/ImagePreviewScreen.js#L139-L145)
- [ImagePreviewScreen.js:179-196](file://StegDetect/src/screens/ImagePreviewScreen.js#L179-L196)

## Architecture Overview

The ImagePreviewScreen participates in a well-structured three-tier architecture that separates concerns effectively:

```mermaid
sequenceDiagram
participant User as User
participant Home as HomeScreen
participant Preview as ImagePreviewScreen
participant Utils as ImageCompression
participant API as Analysis API
participant Storage as Storage Service
participant Result as ResultScreen
User->>Home : Select Image
Home->>Preview : Navigate with imageUri
Preview->>Preview : Load image dimensions
User->>Preview : Tap "Analyze Image"
Preview->>Utils : compressImage(imageUri)
Utils-->>Preview : compressedUri
Preview->>Utils : createThumbnail(imageUri)
Utils-->>Preview : thumbnailUri
Preview->>API : analyzeImage(compressedUri)
API-->>Preview : analysis result
Preview->>Storage : saveScan(scanData)
Preview->>Result : Navigate with result
Result-->>User : Display analysis results
```

**Diagram sources**
- [ImagePreviewScreen.js:53-96](file://StegDetect/src/screens/ImagePreviewScreen.js#L53-L96)
- [imageCompression.js:9-33](file://StegDetect/src/utils/imageCompression.js#L9-L33)
- [api.js:55-88](file://StegDetect/src/services/api.js#L55-L88)
- [storage.js:15-39](file://StegDetect/src/services/storage.js#L15-L39)

## Detailed Component Analysis

### ImagePreviewScreen Component

The ImagePreviewScreen implements a comprehensive image preview and confirmation workflow through careful state management and asynchronous processing.

#### State Management Implementation

The component utilizes React's useState and useEffect hooks to manage its dynamic behavior:

```mermaid
flowchart TD
Start([Component Mount]) --> CheckURI{"imageUri exists?"}
CheckURI --> |No| ShowError["Display Error State"]
CheckURI --> |Yes| LoadInfo["Load Image Dimensions"]
LoadInfo --> SetInfo["Set imageInfo State"]
SetInfo --> RenderUI["Render Preview UI"]
RenderUI --> UserAction{"User Action"}
UserAction --> |Analyze| StartAnalysis["Begin Analysis Process"]
UserAction --> |Choose Different| GoBack["Navigate Back"]
StartAnalysis --> ShowLoading["Show Loading Spinner"]
ShowLoading --> CompressImage["Compress Image"]
CompressImage --> CreateThumbnail["Create Thumbnail"]
CreateThumbnail --> CallAPI["Call Analysis API"]
CallAPI --> SaveHistory["Save to History"]
SaveHistory --> NavigateResult["Navigate to Result"]
NavigateResult --> End([Complete])
GoBack --> End
ShowError --> End
```

**Diagram sources**
- [ImagePreviewScreen.js:38-51](file://StegDetect/src/screens/ImagePreviewScreen.js#L38-L51)
- [ImagePreviewScreen.js:53-96](file://StegDetect/src/screens/ImagePreviewScreen.js#L53-L96)

#### Image Compression Integration

The screen integrates with specialized compression utilities to optimize image processing:

- **Compression Process**: Resizes images to maximum dimensions while maintaining quality
- **Thumbnail Generation**: Creates optimized thumbnails for history display
- **Dimension Extraction**: Retrieves original image dimensions for user feedback

#### Navigation Integration

The component seamlessly integrates with the navigation system:

- **Route Parameters**: Receives `imageUri` through navigation parameters
- **State Persistence**: Maintains analysis state across navigation transitions
- **Error Handling**: Provides fallback navigation for invalid selections

**Section sources**
- [ImagePreviewScreen.js:28-200](file://StegDetect/src/screens/ImagePreviewScreen.js#L28-L200)
- [imageCompression.js:9-86](file://StegDetect/src/utils/imageCompression.js#L9-L86)

### Image Compression Utilities

The imageCompression module provides essential image processing capabilities:

#### Compression Algorithm

The compression process implements a two-stage optimization pipeline:

1. **Resizing Operation**: Reduces image dimensions to configured maximum values
2. **Quality Optimization**: Applies compression with configurable quality settings
3. **Format Standardization**: Converts images to standardized JPEG format

#### Thumbnail Creation

The thumbnail generation process creates optimized previews for history display:

- **Size Optimization**: Generates square thumbnails at configurable dimensions
- **Quality Balance**: Maintains visual quality while reducing file size
- **Fallback Handling**: Returns original URI if thumbnail creation fails

#### Dimension Retrieval

The dimension extraction utility provides essential image metadata:

- **Non-Destructive Processing**: Extracts dimensions without modifying original image
- **Error Recovery**: Returns zero dimensions on processing failures
- **Performance Optimization**: Minimizes processing overhead

**Section sources**
- [imageCompression.js:9-63](file://StegDetect/src/utils/imageCompression.js#L9-L63)
- [imageCompression.js:70-86](file://StegDetect/src/utils/imageCompression.js#L70-L86)

### Button Component Integration

The ImagePreviewScreen leverages the reusable Button component for consistent user interaction:

#### Variant System

The button component supports multiple visual variants:

- **Primary Button**: Used for main actions with prominent styling
- **Secondary Button**: Used for alternative actions with subdued appearance
- **Loading States**: Automatic loading indicators during asynchronous operations

#### Theme Integration

The button component dynamically adapts to the current theme:

- **Color Adaptation**: Automatically adjusts colors based on theme preferences
- **Accessibility Compliance**: Maintains proper contrast ratios across themes
- **Consistent Behavior**: Ensures uniform interaction patterns throughout the app

**Section sources**
- [Button.js:34-82](file://StegDetect/src/components/Button.js#L34-L82)
- [ImagePreviewScreen.js:180-195](file://StegDetect/src/screens/ImagePreviewScreen.js#L180-L195)

## Dependency Analysis

The ImagePreviewScreen component exhibits well-managed dependencies that support maintainable architecture:

```mermaid
graph LR
subgraph "External Dependencies"
RN[React Native Core]
Expo[Expo Image Manipulator]
Axios[Axios HTTP Client]
AsyncStorage[Async Storage]
end
subgraph "Internal Dependencies"
Button[Button Component]
ImageUtils[imageCompression Utilities]
APIService[API Service]
StorageService[Storage Service]
Config[Configuration Constants]
end
Preview[ImagePreviewScreen] --> Button
Preview --> ImageUtils
Preview --> APIService
Preview --> StorageService
Preview --> Config
ImageUtils --> Expo
APIService --> Axios
StorageService --> AsyncStorage
APIService --> Config
ImageUtils --> Config
```

**Diagram sources**
- [ImagePreviewScreen.js:12-16](file://StegDetect/src/screens/ImagePreviewScreen.js#L12-L16)
- [api.js:1-12](file://StegDetect/src/services/api.js#L1-L12)
- [storage.js:1-2](file://StegDetect/src/services/storage.js#L1-L2)

### Component Coupling Analysis

The screen demonstrates appropriate separation of concerns:

- **High Cohesion**: Related functionality is grouped within the component
- **Low Coupling**: External dependencies are minimized and well-defined
- **Interface Contracts**: Clear boundaries between component responsibilities

### Circular Dependency Prevention

The architecture avoids circular dependencies through:

- **Unidirectional Data Flow**: Clear direction of data movement through the system
- **Service Layer Abstraction**: Business logic encapsulated in dedicated services
- **Configuration Centralization**: Shared configuration prevents cross-references

**Section sources**
- [ImagePreviewScreen.js:12-16](file://StegDetect/src/screens/ImagePreviewScreen.js#L12-L16)
- [api.js:1-12](file://StegDetect/src/services/api.js#L1-L12)
- [storage.js:1-2](file://StegDetect/src/services/storage.js#L1-L2)

## Performance Considerations

The ImagePreviewScreen implements several performance optimizations:

### Memory Management

- **Lazy Loading**: Image dimensions are loaded asynchronously to prevent blocking
- **Resource Cleanup**: Proper cleanup of compression resources after operations
- **State Optimization**: Minimal state updates to reduce re-render cycles

### Network Efficiency

- **Compression First**: Images are compressed before network transmission
- **Error Recovery**: Graceful degradation if compression fails
- **Timeout Handling**: Configurable timeouts for API requests

### User Experience Optimization

- **Progress Indicators**: Loading states provide immediate feedback
- **Responsive Design**: Dynamic sizing adapts to different screen sizes
- **Touch Interactions**: Optimized touch targets for mobile devices

## Troubleshooting Guide

### Common Issues and Solutions

#### Image Loading Failures

**Problem**: Images fail to load or display incorrectly
**Causes**: 
- Invalid image URI format
- Network connectivity issues
- Unsupported image formats

**Solutions**:
- Verify image URI validity before navigation
- Implement retry mechanisms for failed loads
- Validate image format compatibility

#### Analysis Process Errors

**Problem**: Analysis fails during processing
**Causes**:
- Compression failures
- API connectivity issues
- Invalid response formats

**Solutions**:
- Fallback to original image if compression fails
- Implement comprehensive error handling
- Provide user-friendly error messages

#### Navigation Issues

**Problem**: Users cannot navigate between screens
**Causes**:
- Missing route parameters
- Navigation container not ready
- State synchronization issues

**Solutions**:
- Validate route parameters before processing
- Check navigation container readiness
- Implement proper state cleanup

**Section sources**
- [ImagePreviewScreen.js:86-96](file://StegDetect/src/screens/ImagePreviewScreen.js#L86-L96)
- [imageCompression.js:28-32](file://StegDetect/src/utils/imageCompression.js#L28-L32)
- [api.js:35-47](file://StegDetect/src/services/api.js#L35-L47)

## Conclusion

The ImagePreviewScreen component successfully fulfills its role as a critical interface in the StegDetect application's image analysis workflow. Through careful implementation of state management, responsive design, and robust error handling, it provides users with a reliable and intuitive confirmation experience.

The component's architecture demonstrates excellent separation of concerns, with clear boundaries between presentation, business logic, and data persistence. Its integration with compression utilities, API services, and storage systems showcases effective modular design principles.

Key strengths of the implementation include:
- **User-Centric Design**: Intuitive controls and clear feedback mechanisms
- **Performance Optimization**: Efficient image processing and memory management
- **Error Resilience**: Comprehensive error handling and graceful degradation
- **Maintainable Architecture**: Clean separation of concerns and well-defined interfaces

The screen serves as an exemplary implementation of mobile application state management and user interface design, providing a solid foundation for the broader StegDetect application ecosystem.