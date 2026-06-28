# Result Screen

<cite>
**Referenced Files in This Document**
- [ResultScreen.js](file://StegDetect/src/screens/ResultScreen.js)
- [ResultCard.js](file://StegDetect/src/components/ResultCard.js)
- [Button.js](file://StegDetect/src/components/Button.js)
- [api.js](file://StegDetect/src/services/api.js)
- [storage.js](file://StegDetect/src/services/storage.js)
- [imageCompression.js](file://StegDetect/src/utils/imageCompression.js)
- [config.js](file://StegDetect/src/constants/config.js)
- [colors.js](file://StegDetect/src/constants/colors.js)
- [App.js](file://StegDetect/App.js)
- [ImagePreviewScreen.js](file://StegDetect/src/screens/ImagePreviewScreen.js)
- [HomeScreen.js](file://StegDetect/src/screens/HomeScreen.js)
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
The Result Screen is the final stage in the steganography detection workflow, displaying the AI model's analysis outcome with comprehensive visualization of prediction results and confidence scores. This screen serves as the user interface for presenting complex analytical data in an accessible format, complete with actionable navigation options and sharing capabilities.

The screen integrates multiple subsystems: the AI prediction service, local storage for result persistence, image sharing functionality, and responsive UI components that adapt to user preferences and device capabilities.

## Project Structure
The Result Screen is part of a modular React Native application organized by feature domains:

```mermaid
graph TB
subgraph "Navigation Layer"
App[App.js]
StackNavigator[Stack Navigator]
end
subgraph "Screens"
Home[HomeScreen.js]
Preview[ImagePreviewScreen.js]
Result[ResultScreen.js]
History[HistoryScreen.js]
end
subgraph "Components"
ResultCard[ResultCard.js]
Button[Button.js]
LoadingSpinner[LoadingSpinner.js]
ThemeToggle[ThemeToggle.js]
end
subgraph "Services"
API[api.js]
Storage[storage.js]
end
subgraph "Utilities"
ImageUtils[imageCompression.js]
Config[config.js]
Colors[colors.js]
end
App --> StackNavigator
StackNavigator --> Home
StackNavigator --> Preview
StackNavigator --> Result
StackNavigator --> History
Result --> ResultCard
Result --> Button
Preview --> API
Preview --> Storage
Preview --> ImageUtils
Result --> API
Result --> Storage
API --> Config
Storage --> Config
Result --> Colors
Preview --> Colors
Home --> Colors
```

**Diagram sources**
- [App.js:52-99](file://StegDetect/App.js#L52-L99)
- [ResultScreen.js:71-136](file://StegDetect/src/screens/ResultScreen.js#L71-L136)
- [ImagePreviewScreen.js:28-200](file://StegDetect/src/screens/ImagePreviewScreen.js#L28-L200)

**Section sources**
- [App.js:19-101](file://StegDetect/App.js#L19-L101)
- [ResultScreen.js:15-23](file://StegDetect/src/screens/ResultScreen.js#L15-L23)

## Core Components
The Result Screen orchestrates several key components to deliver a comprehensive user experience:

### Layout Structure
The screen follows a responsive vertical layout with distinct sections:
- **Header**: Analysis Result title with theme-aware styling
- **Result Card**: Primary visualization of prediction and confidence
- **Image Preview**: Display of the analyzed image
- **Explanation Section**: Human-readable interpretation of results
- **Action Buttons**: Navigation and sharing controls

### State Management
The screen manages minimal state focused on:
- Route parameters containing result data and image URI
- Dynamic theme color application
- User action handlers for navigation and sharing

### Integration Points
- **API Service**: Receives prediction results from the AI analysis
- **Storage Service**: Persists analysis history for future reference
- **Sharing Service**: Provides native platform sharing capabilities
- **Theme System**: Adapts UI appearance to user preferences

**Section sources**
- [ResultScreen.js:71-136](file://StegDetect/src/screens/ResultScreen.js#L71-L136)
- [ResultCard.js:16-99](file://StegDetect/src/components/ResultCard.js#L16-L99)

## Architecture Overview
The Result Screen participates in a three-screen navigation flow that culminates in result presentation:

```mermaid
sequenceDiagram
participant User as User
participant Home as HomeScreen
participant Preview as ImagePreviewScreen
participant Result as ResultScreen
participant API as API Service
participant Storage as Storage Service
participant Share as Sharing Service
User->>Home : Open App
Home->>User : Upload Image Option
User->>Home : Select Image
Home->>Preview : Navigate with imageUri
Preview->>Preview : Compress & Analyze
Preview->>API : analyzeImage(imageUri)
API-->>Preview : {prediction, confidence}
Preview->>Storage : saveScan(scanData)
Preview->>Result : Navigate with {result, imageUri}
Result->>Result : Render ResultCard
Result->>Share : Share Result (optional)
Result->>User : Display Analysis Results
```

**Diagram sources**
- [App.js:60-88](file://StegDetect/App.js#L60-L88)
- [ImagePreviewScreen.js:53-96](file://StegDetect/src/screens/ImagePreviewScreen.js#L53-L96)
- [ResultScreen.js:29-58](file://StegDetect/src/screens/ResultScreen.js#L29-L58)

## Detailed Component Analysis

### ResultScreen Component
The ResultScreen serves as the central orchestrator for displaying analysis results with comprehensive user interface elements.

#### Layout Structure and Styling
The screen employs a structured layout with consistent spacing and theme-aware color application:

```mermaid
flowchart TD
Container[SafeAreaView Container] --> Content[ScrollView Content]
Content --> Header[Header Title]
Content --> ResultCard[ResultCard Component]
Content --> ImageSection[Analyzed Image Section]
Content --> ExplanationCard[Explanation Section]
Content --> ButtonContainer[Action Buttons]
ImageSection --> Image[Image Component]
ExplanationCard --> ExplanationText[Explanation Text]
ButtonContainer --> ScanButton[Scan Another Button]
ButtonContainer --> HistoryButton[View History Button]
ButtonContainer --> ShareButton[Share Result Button]
```

**Diagram sources**
- [ResultScreen.js:71-136](file://StegDetect/src/screens/ResultScreen.js#L71-L136)

#### Prediction Display Logic
The screen implements intelligent prediction interpretation:

```mermaid
flowchart TD
Input[result.prediction] --> CheckStego{Contains "stego"?}
CheckStego --> |Yes| StegoResult[Stego Detected]
CheckStego --> |No| NormalResult[Normal Image]
StegoResult --> StegoColors[Use Danger Colors]
NormalResult --> NormalColors[Use Success Colors]
StegoColors --> ConfidenceDisplay[Display Confidence Score]
NormalColors --> ConfidenceDisplay
ConfidenceDisplay --> ProgressBar[Visual Progress Bar]
ConfidenceDisplay --> Threshold[Confidence Threshold]
```

**Diagram sources**
- [ResultScreen.js:26-27](file://StegDetect/src/screens/ResultScreen.js#L26-L27)
- [ResultCard.js:17-22](file://StegDetect/src/components/ResultCard.js#L17-L22)

#### Confidence Scoring Visualization
The ResultCard component provides comprehensive confidence representation:

```mermaid
classDiagram
class ResultCard {
+string prediction
+number confidence
+Object colors
-boolean isStego
-number confidencePercent
+getResultDisplay() Object
+render() JSX.Element
}
class ConfidenceVisualization {
+confidencePercent : number
+progressBar : View
+thresholdDescription : Text
+icon : Text
+title : Text
+subtitle : Text
}
ResultCard --> ConfidenceVisualization : "renders"
```

**Diagram sources**
- [ResultCard.js:16-99](file://StegDetect/src/components/ResultCard.js#L16-L99)

#### Result Interpretation System
The screen provides contextual explanations based on analysis outcomes:

| Confidence Range | Interpretation | Visual Indicator |
|------------------|----------------|------------------|
| 90-100% | Very high confidence | Red danger indicators |
| 70-89% | High confidence | Red danger indicators |
| 50-69% | Moderate confidence | Orange warning indicators |
| 0-49% | Low confidence | Yellow warning indicators |

**Section sources**
- [ResultScreen.js:60-69](file://StegDetect/src/screens/ResultScreen.js#L60-L69)
- [ResultCard.js:88-96](file://StegDetect/src/components/ResultCard.js#L88-L96)

### ResultCard Component
The ResultCard provides the primary visualization for analysis results with comprehensive confidence scoring.

#### Data Processing Pipeline
The component transforms raw prediction data into user-friendly visual elements:

```mermaid
flowchart TD
RawData[prediction, confidence] --> ParsePrediction[Parse Prediction Text]
RawData --> ParseConfidence[Parse Confidence Value]
ParsePrediction --> CheckType{Is Stego?}
CheckType --> |Yes| StegoColors[Set Danger Colors]
CheckType --> |No| SuccessColors[Set Success Colors]
ParseConfidence --> FormatPercent[Format to Percentage]
FormatPercent --> CreateDisplay[Create Display Object]
StegoColors --> CreateDisplay
SuccessColors --> CreateDisplay
CreateDisplay --> RenderUI[Render UI Components]
```

**Diagram sources**
- [ResultCard.js:16-43](file://StegDetect/src/components/ResultCard.js#L16-L43)

#### Visual Elements
The ResultCard renders multiple visual components:

1. **Icon Display**: Emoji-based indicators (⚠️ for stego, ✓ for normal)
2. **Title and Subtitle**: Clear textual representation of results
3. **Confidence Section**: Percentage display with descriptive labels
4. **Progress Bar**: Visual confidence indicator
5. **Threshold Description**: Contextual interpretation of confidence level

#### Color System Integration
The component dynamically applies theme-appropriate colors:
- **Success Theme**: Green indicators for normal images
- **Danger Theme**: Red indicators for stego detection
- **Adaptive Backgrounds**: Light variants for icon containers

**Section sources**
- [ResultCard.js:45-98](file://StegDetect/src/components/ResultCard.js#L45-L98)
- [colors.js:3-77](file://StegDetect/src/constants/colors.js#L3-L77)

### API Integration and Data Flow
The ResultScreen receives processed data from the analysis pipeline:

```mermaid
sequenceDiagram
participant Preview as ImagePreviewScreen
participant API as API Service
participant Storage as Storage Service
participant Result as ResultScreen
Preview->>API : analyzeImage(compressedUri)
API-->>Preview : {prediction, confidence}
Preview->>Storage : saveScan(scanData)
Preview->>Result : navigate('Result', {result, imageUri})
Result->>Result : render ResultCard
Result->>Result : display explanation
```

**Diagram sources**
- [ImagePreviewScreen.js:65-84](file://StegDetect/src/screens/ImagePreviewScreen.js#L65-L84)
- [api.js:55-88](file://StegDetect/src/services/api.js#L55-L88)

### Sharing Functionality
The ResultScreen provides native platform sharing capabilities:

```mermaid
flowchart TD
ShareButton[Share Result Button] --> CheckAvailability{Sharing Available?}
CheckAvailability --> |No| ShowAlert[Show Unavailable Alert]
CheckAvailability --> |Yes| CreateMessage[Create Share Message]
CreateMessage --> ShareImage[Share Image]
ShareImage --> Success[Show Success]
ShareImage --> Error[Show Error Alert]
ShowAlert --> End[End]
Success --> End
Error --> End
```

**Diagram sources**
- [ResultScreen.js:37-58](file://StegDetect/src/screens/ResultScreen.js#L37-L58)

**Section sources**
- [ResultScreen.js:37-58](file://StegDetect/src/screens/ResultScreen.js#L37-L58)

## Dependency Analysis
The Result Screen maintains loose coupling with external systems while providing cohesive functionality.

### Component Dependencies
```mermaid
graph LR
ResultScreen --> ResultCard
ResultScreen --> Button
ResultScreen --> Sharing[expo-sharing]
ResultCard --> Colors[Theme Colors]
Button --> Colors
ResultScreen --> Colors
ResultScreen --> Navigation[React Navigation]
ResultScreen -.-> API[API Service]
ResultScreen -.-> Storage[Storage Service]
```

**Diagram sources**
- [ResultScreen.js:10-13](file://StegDetect/src/screens/ResultScreen.js#L10-L13)
- [ResultCard.js:1-6](file://StegDetect/src/components/ResultCard.js#L1-L6)

### External Service Integration
The screen integrates with multiple external services:

| Service | Purpose | Integration Method |
|---------|---------|-------------------|
| API Service | Prediction data retrieval | Direct function call |
| Storage Service | Result persistence | Asynchronous operations |
| Sharing Service | Native sharing | Platform-specific APIs |
| Theme System | Visual adaptation | Color prop injection |

### Navigation Flow
The Result Screen participates in a well-defined navigation sequence:

```mermaid
stateDiagram-v2
[*] --> Home
Home --> ImagePreview : Upload Image
ImagePreview --> Result : Analysis Complete
Result --> Home : Scan Another
Result --> History : View History
Result --> [*] : Share Result
```

**Diagram sources**
- [App.js:60-98](file://StegDetect/App.js#L60-L98)

**Section sources**
- [ResultScreen.js:29-35](file://StegDetect/src/screens/ResultScreen.js#L29-L35)
- [App.js:60-88](file://StegDetect/App.js#L60-L88)

## Performance Considerations
The Result Screen is designed for optimal performance in resource-constrained mobile environments:

### Memory Management
- **Lazy Loading**: Images are loaded only when needed
- **Component Reusability**: Shared components minimize memory footprint
- **Theme Optimization**: Static color objects reduce re-render cycles

### Network Efficiency
- **Minimal Data Transfer**: Results are passed as route parameters
- **Direct Rendering**: No additional API calls for result display
- **Efficient State Updates**: Minimal state changes during lifecycle

### UI Responsiveness
- **Flat Component Structure**: Reduces rendering complexity
- **Optimized Layout**: Single-column scrollable design
- **Consistent Dimensions**: Predictable sizing reduces layout thrashing

## Troubleshooting Guide

### Common Issues and Solutions

#### Result Display Problems
**Issue**: Incorrect prediction interpretation
**Cause**: Case sensitivity in prediction text parsing
**Solution**: The system uses case-insensitive comparison for "stego" detection

#### Sharing Functionality
**Issue**: Sharing unavailable on device
**Solution**: The screen checks availability before attempting to share and displays appropriate alerts

#### Navigation Issues
**Issue**: Unable to return to home screen
**Solution**: Uses navigation.replace to ensure clean state transitions

#### Error Handling
The Result Screen implements comprehensive error handling:
- **API Errors**: Displayed through alert dialogs with user-friendly messages
- **Network Failures**: Graceful degradation with retry suggestions
- **File Access Issues**: Fallback to original image URIs when compressed versions fail

**Section sources**
- [ResultScreen.js:39-41](file://StegDetect/src/screens/ResultScreen.js#L39-L41)
- [ResultScreen.js:54-57](file://StegDetect/src/screens/ResultScreen.js#L54-L57)

## Conclusion
The Result Screen successfully transforms complex AI analysis data into an accessible, visually appealing interface. Through strategic component composition, robust error handling, and seamless integration with the broader application ecosystem, it provides users with clear insights into steganography detection results.

Key strengths include:
- **Intuitive Visualization**: Clear confidence scoring with contextual interpretation
- **Responsive Design**: Adaptive theming and layout for diverse devices
- **Seamless Integration**: Smooth navigation flow from analysis to result presentation
- **Robust Error Handling**: Comprehensive user feedback for various failure scenarios

The screen serves as an excellent example of balancing technical complexity with user accessibility, making sophisticated AI analysis results comprehensible to non-expert users while maintaining professional-grade functionality.