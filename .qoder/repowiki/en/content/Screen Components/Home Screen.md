# Home Screen

<cite>
**Referenced Files in This Document**
- [HomeScreen.js](file://StegDetect/src/screens/HomeScreen.js)
- [App.js](file://StegDetect/App.js)
- [useImagePicker.js](file://StegDetect/src/hooks/useImagePicker.js)
- [useTheme.js](file://StegDetect/src/hooks/useTheme.js)
- [Button.js](file://StegDetect/src/components/Button.js)
- [ThemeToggle.js](file://StegDetect/src/components/ThemeToggle.js)
- [colors.js](file://StegDetect/src/constants/colors.js)
- [config.js](file://StegDetect/src/constants/config.js)
- [ImagePreviewScreen.js](file://StegDetect/src/screens/ImagePreviewScreen.js)
- [HistoryScreen.js](file://StegDetect/src/screens/HistoryScreen.js)
- [HistoryItem.js](file://StegDetect/src/components/HistoryItem.js)
- [storage.js](file://StegDetect/src/services/storage.js)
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
The HomeScreen serves as the primary entry point for the AI Steganography Detection App, providing users with immediate access to steganography detection capabilities and navigation options. This screen presents a clean, intuitive interface that guides users through the process of uploading images for analysis while showcasing the application's key features and capabilities.

The screen focuses on three core objectives: enabling image selection through integrated upload functionality, facilitating quick navigation to historical analysis results, and presenting feature highlights that communicate the app's AI-powered steganography detection capabilities. Built with React Native and styled with a comprehensive theming system, the HomeScreen delivers a responsive, accessible user experience across different device sizes and platform preferences.

## Project Structure
The HomeScreen is part of a modular React Native application organized around distinct functional areas:

```mermaid
graph TB
subgraph "Application Layer"
App[App.js]
Navigator[Navigation Container]
end
subgraph "Screen Layer"
Home[HomeScreen.js]
Preview[ImagePreviewScreen.js]
Result[ResultScreen.js]
History[HistoryScreen.js]
end
subgraph "Hook Layer"
Theme[useTheme.js]
ImagePicker[useImagePicker.js]
end
subgraph "Component Layer"
Button[Button.js]
ThemeToggle[ThemeToggle.js]
HistoryItem[HistoryItem.js]
end
subgraph "Service Layer"
Storage[storage.js]
Config[config.js]
Colors[colors.js]
end
App --> Navigator
Navigator --> Home
Navigator --> Preview
Navigator --> Result
Navigator --> History
Home --> Theme
Home --> ImagePicker
Home --> Button
Home --> ThemeToggle
Preview --> Storage
History --> Storage
History --> HistoryItem
Theme --> Colors
ImagePicker --> Config
```

**Diagram sources**
- [App.js:1-102](file://StegDetect/App.js#L1-L102)
- [HomeScreen.js:1-244](file://StegDetect/src/screens/HomeScreen.js#L1-L244)

**Section sources**
- [App.js:1-102](file://StegDetect/App.js#L1-L102)
- [HomeScreen.js:1-244](file://StegDetect/src/screens/HomeScreen.js#L1-L244)

## Core Components
The HomeScreen integrates several key components that work together to deliver a cohesive user experience:

### Primary Layout Elements
- **SafeAreaView**: Provides safe area insets for modern devices with notches or home indicators
- **ScrollView**: Enables vertical scrolling for content that exceeds screen height
- **ThemeToggle**: Allows users to switch between light and dark themes
- **Button Components**: Two primary buttons for upload and history navigation

### Feature Presentation System
The screen showcases four core features through a structured feature list:
- Camera and Gallery Support
- AI-Powered Analysis
- Confidence Scoring
- Scan History

Each feature is presented with an icon and descriptive text, maintaining visual consistency with the application's theming system.

**Section sources**
- [HomeScreen.js:38-139](file://StegDetect/src/screens/HomeScreen.js#L38-L139)
- [Button.js:1-135](file://StegDetect/src/components/Button.js#L1-L135)
- [ThemeToggle.js:1-55](file://StegDetect/src/components/ThemeToggle.js#L1-L55)

## Architecture Overview
The HomeScreen participates in a well-structured navigation flow that connects users from the initial screen to analysis results:

```mermaid
sequenceDiagram
participant User as "User"
participant Home as "HomeScreen"
participant Picker as "useImagePicker"
participant App as "App Container"
participant Preview as "ImagePreviewScreen"
participant History as "HistoryScreen"
User->>Home : Open App
Home->>Home : Display welcome message
Home->>Home : Show feature highlights
User->>Home : Tap "Upload Image"
Home->>Picker : showImagePickerOptions()
Picker->>Picker : Request permissions
Picker->>Picker : Launch image picker/camera
Picker-->>App : imageUri (when selected)
App->>App : Navigate to ImagePreview
User->>Preview : Tap "Analyze Image"
Preview->>Preview : Compress and process image
Preview->>Preview : Call AI analysis API
Preview->>Preview : Save to history
Preview-->>User : Show results
User->>Home : Tap "View History"
Home->>History : Navigate to HistoryScreen
History->>History : Load stored scan history
History-->>User : Display scan results
Note over Home,History : Navigation flow between screens
```

**Diagram sources**
- [App.js:33-45](file://StegDetect/App.js#L33-L45)
- [HomeScreen.js:30-36](file://StegDetect/src/screens/HomeScreen.js#L30-L36)
- [useImagePicker.js:121-140](file://StegDetect/src/hooks/useImagePicker.js#L121-L140)

The architecture demonstrates clear separation of concerns:
- **State Management**: Centralized in the App container using React hooks
- **Navigation**: Managed through React Navigation with type-safe parameters
- **Data Persistence**: Handled through AsyncStorage with structured service layer
- **UI Theming**: Implemented through a comprehensive color system with theme switching

**Section sources**
- [App.js:23-101](file://StegDetect/App.js#L23-L101)
- [HomeScreen.js:13-29](file://StegDetect/src/screens/HomeScreen.js#L13-L29)

## Detailed Component Analysis

### HomeScreen Implementation
The HomeScreen component implements a comprehensive interface designed for optimal user onboarding and feature discovery:

#### Layout Structure
The screen follows a hierarchical layout pattern:
1. **Header Section**: Contains theme toggle in top-right position
2. **Logo Area**: Prominent circular logo with search icon
3. **Content Area**: Centered messaging and feature presentation
4. **Action Buttons**: Primary and secondary call-to-action buttons
5. **Features Section**: Highlighted capabilities with icons
6. **Footer**: Version information display

#### State Management Patterns
The component receives all necessary state and handlers as props, following React best practices:
- **Navigation Control**: `navigation.navigate()` for screen transitions
- **Theme Management**: `toggleTheme()` and `isDark` state for appearance switching
- **Image Selection**: `showImagePicker()` callback for initiating image selection
- **Color Theming**: `colors` object for dynamic styling

#### Interaction Handlers
Two primary interaction handlers manage user actions:
- **handleUploadPress()**: Triggers image picker options dialog
- **handleHistoryPress()**: Navigates to scan history screen

```mermaid
flowchart TD
Start([HomeScreen Mount]) --> RenderLayout["Render Layout Structure"]
RenderLayout --> SetupHandlers["Setup Event Handlers"]
SetupHandlers --> WaitUser["Wait for User Interaction"]
WaitUser --> UploadClick{"Upload Button Clicked?"}
UploadClick --> |Yes| ShowPicker["Show Image Picker Options"]
ShowPicker --> WaitSelection["Wait for Selection"]
WaitSelection --> |Gallery Selected| PickImage["Launch Image Library"]
WaitSelection --> |Camera Selected| TakePhoto["Launch Camera"]
WaitSelection --> |Cancelled| WaitUser
PickImage --> NavigatePreview["Navigate to ImagePreview"]
TakePhoto --> NavigatePreview
WaitUser --> HistoryClick{"History Button Clicked?"}
HistoryClick --> |Yes| NavigateHistory["Navigate to History"]
HistoryClick --> |No| WaitUser
NavigatePreview --> End([Analysis Flow])
NavigateHistory --> End
```

**Diagram sources**
- [HomeScreen.js:30-36](file://StegDetect/src/screens/HomeScreen.js#L30-L36)
- [useImagePicker.js:121-140](file://StegDetect/src/hooks/useImagePicker.js#L121-L140)

**Section sources**
- [HomeScreen.js:13-140](file://StegDetect/src/screens/HomeScreen.js#L13-L140)

### Theme Integration
The HomeScreen seamlessly integrates with the application's theming system:

#### Color System Architecture
The theming system provides consistent color palettes across light and dark modes:
- **Background Colors**: Primary backgrounds for containers and surfaces
- **Text Colors**: Hierarchical text colors for different content levels
- **Primary Colors**: Brand colors for accents and interactive elements
- **Status Colors**: Semantic colors for success, danger, and warning states
- **UI Element Colors**: Borders, dividers, and shadow effects

#### Dynamic Styling Implementation
All styled components receive dynamic color values through the `colors` prop:
- Background colors adapt to current theme
- Text colors adjust for readability in different contexts
- Interactive element colors reflect current theme state
- Shadow and border colors maintain visual consistency

**Section sources**
- [colors.js:1-93](file://StegDetect/src/constants/colors.js#L1-L93)
- [HomeScreen.js:39-139](file://StegDetect/src/screens/HomeScreen.js#L39-L139)

### Responsive Design Implementation
The HomeScreen implements responsive design principles for optimal cross-device performance:

#### Adaptive Layout Properties
- **Flexible Containers**: Percentage-based widths with safe horizontal padding
- **Dynamic Spacing**: Consistent spacing ratios that scale with screen size
- **Responsive Typography**: Font sizes that adapt to different screen densities
- **Touch Target Optimization**: Minimum 44px touch targets for accessibility

#### Platform-Specific Considerations
- **Safe Area Insets**: Automatic padding for devices with notches or home indicators
- **Scroll Behavior**: Optimized scroll views with appropriate content sizing
- **Keyboard Avoidance**: Proper layout adjustments for input focus states

**Section sources**
- [HomeScreen.js:142-241](file://StegDetect/src/screens/HomeScreen.js#L142-L241)

### Accessibility Features
The HomeScreen incorporates comprehensive accessibility features:

#### Visual Accessibility
- **Color Contrast**: High contrast ratios between text and backgrounds
- **Text Scaling**: Support for dynamic font scaling without layout breaks
- **Focus Indicators**: Visible focus states for keyboard navigation
- **Color Independence**: Information conveyed through multiple modalities

#### Interaction Accessibility
- **Touch Target Sizing**: Adequate size for finger interaction
- **Gesture Support**: Alternative navigation methods for different abilities
- **Screen Reader Support**: Proper semantic structure and labeling
- **Motion Sensitivity**: Reduced motion options for comfort

**Section sources**
- [HomeScreen.js:39-139](file://StegDetect/src/screens/HomeScreen.js#L39-L139)
- [Button.js:84-105](file://StegDetect/src/components/Button.js#L84-L105)

## Dependency Analysis
The HomeScreen maintains minimal dependencies while integrating with essential application services:

```mermaid
classDiagram
class HomeScreen {
+navigation Object
+colors Object
+isDark Boolean
+toggleTheme Function
+showImagePicker Function
+handleUploadPress() void
+handleHistoryPress() void
}
class Button {
+title String
+onPress Function
+variant String
+loading Boolean
+disabled Boolean
+colors Object
}
class ThemeToggle {
+isDark Boolean
+onToggle Function
+colors Object
}
class useImagePicker {
+imageUri String
+pickImage Function
+takePhoto Function
+showImagePickerOptions Function
+clearImage Function
+isLoading Boolean
}
class useTheme {
+theme String
+colors Object
+toggleTheme Function
+isDark Boolean
+isLoading Boolean
}
HomeScreen --> Button : "uses"
HomeScreen --> ThemeToggle : "uses"
HomeScreen --> useImagePicker : "depends on"
HomeScreen --> useTheme : "depends on"
HomeScreen --> App : "navigates to"
```

**Diagram sources**
- [HomeScreen.js:23-29](file://StegDetect/src/screens/HomeScreen.js#L23-L29)
- [Button.js:23-33](file://StegDetect/src/components/Button.js#L23-L33)
- [ThemeToggle.js:17-32](file://StegDetect/src/components/ThemeToggle.js#L17-L32)

### External Dependencies
The component relies on several external libraries and frameworks:
- **React Native**: Core framework for cross-platform mobile development
- **React Navigation**: Type-safe navigation with parameter passing
- **Expo Image Picker**: Native image selection and camera functionality
- **Async Storage**: Local data persistence for user preferences and history

### Internal Dependencies
The HomeScreen integrates with multiple internal modules:
- **Button Component**: Reusable UI component with variant support
- **ThemeToggle Component**: Interactive theme switching control
- **useImagePicker Hook**: Abstraction for image selection functionality
- **useTheme Hook**: Centralized theme management and persistence

**Section sources**
- [HomeScreen.js:1-12](file://StegDetect/src/screens/HomeScreen.js#L1-L12)
- [App.js:1-17](file://StegDetect/App.js#L1-L17)

## Performance Considerations
The HomeScreen is designed with performance optimization in mind:

### Memory Management
- **Component Lifecycle**: Efficient rendering with minimal re-renders
- **Event Handler Binding**: Proper memoization to prevent unnecessary bindings
- **Image Loading**: Deferred loading until navigation occurs
- **State Updates**: Batched updates to minimize layout thrashing

### Rendering Optimization
- **Flat Structure**: Minimal nesting reduces render tree complexity
- **Static Content**: Non-changing elements rendered once
- **Dynamic Styling**: Efficient color application without expensive calculations
- **Scroll Performance**: Optimized scroll view with appropriate content sizing

### Network Considerations
While the HomeScreen itself doesn't perform network requests, it sets up the foundation for efficient data flow:
- **Lazy Loading**: Image processing deferred until analysis phase
- **Error Boundaries**: Graceful handling of permission and selection failures
- **Progress Indicators**: Visual feedback during asynchronous operations

## Troubleshooting Guide

### Common Issues and Solutions

#### Permission Denied Errors
**Problem**: Users cannot select images or take photos
**Causes**: Camera or media library permissions not granted
**Solutions**:
- Verify permission prompts are accepted
- Check device settings for permission status
- Implement fallback handling for denied permissions

#### Navigation Issues
**Problem**: Buttons don't trigger navigation
**Causes**: Navigation container not ready or incorrect parameter passing
**Solutions**:
- Ensure navigation container is initialized before navigation
- Verify screen names match navigation stack configuration
- Check parameter structure passed to destination screens

#### Theme Switching Problems
**Problem**: Theme toggle doesn't change appearance
**Causes**: Theme state not properly managed or persisted
**Solutions**:
- Verify theme hook is properly initialized
- Check AsyncStorage for theme preference storage
- Ensure color values are correctly applied to components

#### Styling Consistency Issues
**Problem**: Colors appear inconsistent across components
**Causes**: Direct color usage instead of theme-provided values
**Solutions**:
- Use the provided `colors` prop for all styling
- Verify theme system initialization
- Check for hardcoded color values in component styles

**Section sources**
- [useImagePicker.js:23-50](file://StegDetect/src/hooks/useImagePicker.js#L23-L50)
- [App.js:34-45](file://StegDetect/App.js#L34-L45)
- [useTheme.js:25-44](file://StegDetect/src/hooks/useTheme.js#L25-L44)

## Conclusion
The HomeScreen component successfully fulfills its role as the primary entry point for the AI Steganography Detection App. Through careful design and implementation, it provides users with an intuitive pathway to steganography detection capabilities while maintaining visual consistency and accessibility standards.

The component demonstrates excellent architectural practices through its integration with the theming system, navigation flow, and state management patterns. The use of reusable components and hooks ensures maintainability and scalability as the application evolves.

Key strengths of the implementation include:
- **User-Centered Design**: Clear feature presentation and intuitive navigation
- **Accessibility Compliance**: Comprehensive accessibility features and guidelines
- **Performance Optimization**: Efficient rendering and memory management
- **Maintainable Architecture**: Clean separation of concerns and dependency management

The HomeScreen serves as an excellent foundation for the application's user experience, effectively communicating the app's capabilities while guiding users toward meaningful interactions with the steganography detection features.