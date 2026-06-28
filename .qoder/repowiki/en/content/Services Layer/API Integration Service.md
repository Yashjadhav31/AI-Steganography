# API Integration Service

<cite>
**Referenced Files in This Document**
- [api.js](file://StegDetect/src/services/api.js)
- [config.js](file://StegDetect/src/constants/config.js)
- [imageCompression.js](file://StegDetect/src/utils/imageCompression.js)
- [storage.js](file://StegDetect/src/services/storage.js)
- [ImagePreviewScreen.js](file://StegDetect/src/screens/ImagePreviewScreen.js)
- [App.js](file://StegDetect/App.js)
- [package.json](file://StegDetect/package.json)
- [README.md](file://StegDetect/README.md)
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
This document provides comprehensive API documentation for the AI Steganography Detection App's API integration service. It covers the HTTP client configuration using Axios, the image analysis endpoint (/predict), service initialization, integration patterns with React Native applications, and practical examples of API calls, response parsing, error recovery mechanisms, rate limiting considerations, retry strategies, offline handling, security considerations, request validation, and performance optimization techniques for image processing APIs.

## Project Structure
The API integration service resides in the `src/services/api.js` file and is configured via `src/constants/config.js`. The service integrates with image compression utilities and AsyncStorage for local persistence. The main application orchestrates navigation and passes the selected image URI to the API service.

```mermaid
graph TB
App["App.js<br/>Navigation Orchestrator"] --> Home["HomeScreen.js<br/>Upload Options"]
Home --> ImagePicker["useImagePicker.js<br/>Image Selection Hook"]
ImagePicker --> ImagePreview["ImagePreviewScreen.js<br/>Preview & Analyze"]
ImagePreview --> API["api.js<br/>Axios Client & Interceptors"]
API --> Config["config.js<br/>Base URL & Endpoints"]
API --> Compression["imageCompression.js<br/>Image Utilities"]
API --> Storage["storage.js<br/>Local Persistence"]
```

**Diagram sources**
- [App.js:1-102](file://StegDetect/App.js#L1-L102)
- [ImagePreviewScreen.js:1-287](file://StegDetect/src/screens/ImagePreviewScreen.js#L1-L287)
- [api.js:1-116](file://StegDetect/src/services/api.js#L1-L116)
- [config.js:1-62](file://StegDetect/src/constants/config.js#L1-L62)
- [imageCompression.js:1-136](file://StegDetect/src/utils/imageCompression.js#L1-L136)
- [storage.js:1-161](file://StegDetect/src/services/storage.js#L1-L161)

**Section sources**
- [App.js:1-102](file://StegDetect/App.js#L1-L102)
- [config.js:1-62](file://StegDetect/src/constants/config.js#L1-L62)

## Core Components
- Axios HTTP client configured with base URL, timeout, and interceptors for logging and error handling.
- Image analysis service that prepares multipart/form-data requests and validates responses.
- Configuration constants for API endpoints, timeouts, and file size limits.
- Image compression utilities to optimize upload size and performance.
- Storage service for persisting analysis results locally.

**Section sources**
- [api.js:1-116](file://StegDetect/src/services/api.js#L1-L116)
- [config.js:1-62](file://StegDetect/src/constants/config.js#L1-L62)
- [imageCompression.js:1-136](file://StegDetect/src/utils/imageCompression.js#L1-L136)
- [storage.js:1-161](file://StegDetect/src/services/storage.js#L1-L161)

## Architecture Overview
The API integration follows a layered architecture:
- Presentation Layer: React Native screens and hooks manage user interactions.
- Service Layer: Axios client encapsulates HTTP communication.
- Utility Layer: Image compression and file info extraction.
- Persistence Layer: AsyncStorage stores analysis history.

```mermaid
sequenceDiagram
participant UI as "ImagePreviewScreen.js"
participant API as "api.js"
participant AX as "Axios Client"
participant CFG as "config.js"
participant IMG as "imageCompression.js"
participant STO as "storage.js"
UI->>IMG : "compressImage(imageUri)"
IMG-->>UI : "compressedUri"
UI->>API : "analyzeImage(compressedUri)"
API->>CFG : "ENDPOINTS.PREDICT"
API->>AX : "POST /predict with multipart/form-data"
AX-->>API : "Response {prediction, confidence}"
API->>STO : "saveScan(scanData)"
STO-->>API : "Success"
API-->>UI : "{prediction, confidence}"
```

**Diagram sources**
- [ImagePreviewScreen.js:53-96](file://StegDetect/src/screens/ImagePreviewScreen.js#L53-L96)
- [api.js:55-88](file://StegDetect/src/services/api.js#L55-L88)
- [config.js:10-16](file://StegDetect/src/constants/config.js#L10-L16)
- [imageCompression.js:9-33](file://StegDetect/src/utils/imageCompression.js#L9-L33)
- [storage.js:15-39](file://StegDetect/src/services/storage.js#L15-L39)

## Detailed Component Analysis

### HTTP Client Configuration (Axios)
The Axios client is initialized with:
- Base URL from configuration constants.
- Timeout setting for request duration limits.
- Accept header set to application/json.
- Request interceptor for logging outgoing requests.
- Response interceptor for standardized error handling.

Key behaviors:
- Logging of request method and URL.
- Structured error messages for server errors, network failures, and unexpected errors.
- Centralized error propagation to calling components.

**Section sources**
- [api.js:6-48](file://StegDetect/src/services/api.js#L6-L48)
- [config.js:8, 16](file://StegDetect/src/constants/config.js#L8,L16)

### Image Analysis Endpoint (/predict)
Endpoint specification:
- Method: POST
- Path: /predict (from configuration)
- Content-Type: multipart/form-data
- Request body: image (file field)

Response schema:
- prediction: string ("Stego Image" or "Normal Image")
- confidence: number (0.0 to 1.0)

Validation:
- Response data is validated to ensure presence of prediction and numeric confidence.
- Invalid response format triggers an error.

Integration flow:
- The calling screen compresses the image, creates FormData, and posts to /predict.
- On success, the result is persisted to AsyncStorage.

**Section sources**
- [api.js:55-88](file://StegDetect/src/services/api.js#L55-L88)
- [config.js:11-13](file://StegDetect/src/constants/config.js#L11-L13)
- [README.md:112-131](file://StegDetect/README.md#L112-L131)

### Service Initialization and Endpoint Configuration
Initialization process:
- Axios instance created with baseURL and timeout from config.
- Interceptors registered for request logging and response error handling.
- Convenience functions exported for analysis, connection testing, and base URL updates.

Endpoint configuration:
- BASE_URL: configurable for local development and production environments.
- ENDPOINTS.PREDICT: defines the analysis endpoint path.
- TIMEOUT: request timeout in milliseconds.

**Section sources**
- [api.js:6-12, 108-113](file://StegDetect/src/services/api.js#L6-L12,L108-L113)
- [config.js:4-20](file://StegDetect/src/constants/config.js#L4-L20)

### Integration Patterns with React Native
Integration patterns demonstrated in the codebase:
- Passing image URI from the image picker hook to the preview screen.
- Compressing the image before analysis to reduce upload size.
- Creating thumbnails for history display.
- Navigating to the result screen upon successful analysis.
- Persisting scan results to AsyncStorage.

Practical examples:
- Image compression and thumbnail creation are performed before API calls.
- The analyzeImage function handles FormData construction and response validation.
- Error handling displays user-friendly alerts and logs detailed errors.

**Section sources**
- [ImagePreviewScreen.js:53-96](file://StegDetect/src/screens/ImagePreviewScreen.js#L53-L96)
- [imageCompression.js:9-63](file://StegDetect/src/utils/imageCompression.js#L9-L63)
- [storage.js:15-39](file://StegDetect/src/services/storage.js#L15-L39)

### Authentication Requirements
The API integration does not implement explicit authentication headers or tokens. Authentication, if required by the backend, would need to be added to the Axios configuration or request headers. Current implementation focuses on request/response handling and error management.

**Section sources**
- [api.js:6-12](file://StegDetect/src/services/api.js#L6-L12)

### Error Handling Strategies
Error handling is centralized in the response interceptor:
- Server error responses: extracts error message from response data or constructs a server error message.
- Network errors: provides a user-friendly message indicating no response from the server.
- Unexpected errors: propagates the underlying error message.

Additional validation:
- Response shape validation ensures prediction and confidence fields exist.
- Invalid response format triggers an error.

**Section sources**
- [api.js:26-48](file://StegDetect/src/services/api.js#L26-L48)
- [api.js:75-78](file://StegDetect/src/services/api.js#L75-L78)

### Practical Examples of API Calls and Response Parsing
Example call flow:
- Compress image using compressImage.
- Create FormData with image file info.
- Post to /predict endpoint.
- Validate response and return structured result.
- Save scan to AsyncStorage.

Response parsing:
- Extract prediction and confidence from response data.
- Ensure numeric confidence and valid prediction string.

**Section sources**
- [ImagePreviewScreen.js:58-84](file://StegDetect/src/screens/ImagePreviewScreen.js#L58-L84)
- [api.js:55-88](file://StegDetect/src/services/api.js#L55-L88)

### Rate Limiting Considerations
The current implementation does not include built-in rate limiting or retry mechanisms. For production deployments, consider:
- Implementing exponential backoff retries for transient failures.
- Adding request queuing to prevent exceeding backend rate limits.
- Introducing client-side caching to reduce redundant requests.

[No sources needed since this section provides general guidance]

### Retry Strategies
Recommended retry strategies:
- Exponential backoff with jitter for network failures.
- Idempotent request handling to support retries safely.
- Circuit breaker pattern to temporarily halt requests after repeated failures.

[No sources needed since this section provides general guidance]

### Offline Handling Capabilities
Offline handling considerations:
- The current implementation assumes network connectivity for API calls.
- For offline scenarios, implement local queueing and sync mechanisms.
- Use AsyncStorage to persist pending requests and retry when online.

[No sources needed since this section provides general guidance]

### Security Considerations
Security considerations for the API integration:
- Transport security: ensure HTTPS is used in production environments.
- Input validation: validate file types and sizes before upload.
- Request signing: implement HMAC or JWT-based authentication if required by the backend.
- CORS configuration: configure backend CORS policies appropriately.

[No sources needed since this section provides general guidance]

### Request Validation
Request validation performed:
- Response shape validation to ensure prediction and confidence fields exist.
- File info extraction and MIME type determination for FormData construction.

[No sources needed since this section provides general guidance]

### Performance Optimization Techniques
Performance optimization techniques implemented:
- Image compression reduces upload size and improves response times.
- Thumbnail creation for efficient history display.
- Timeout configuration prevents long-running requests.
- Request/response interceptors provide logging and error handling.

[No sources needed since this section provides general guidance]

## Dependency Analysis
The API integration service depends on:
- Axios for HTTP communication.
- Configuration constants for base URL and endpoints.
- Image compression utilities for preprocessing.
- AsyncStorage for local persistence.

```mermaid
graph LR
API["api.js"] --> AX["axios"]
API --> CFG["config.js"]
API --> IMG["imageCompression.js"]
API --> STO["storage.js"]
IMG --> CFG
STO --> CFG
```

**Diagram sources**
- [api.js:1-3](file://StegDetect/src/services/api.js#L1-L3)
- [config.js:1-62](file://StegDetect/src/constants/config.js#L1-L62)
- [imageCompression.js:1-2](file://StegDetect/src/utils/imageCompression.js#L1-L2)
- [storage.js:1-2](file://StegDetect/src/services/storage.js#L1-L2)

**Section sources**
- [package.json:11-26](file://StegDetect/package.json#L11-L26)
- [api.js:1-3](file://StegDetect/src/services/api.js#L1-L3)

## Performance Considerations
- Image compression reduces payload size and improves upload speed.
- Timeout configuration balances responsiveness with processing time.
- Interceptors provide visibility into request/response timing.
- Consider batching requests and implementing caching for frequently accessed results.

[No sources needed since this section provides general guidance]

## Troubleshooting Guide
Common issues and resolutions:
- API connection failures: verify BASE_URL configuration and network connectivity.
- Invalid response format: ensure backend returns prediction and confidence fields.
- Permission errors: confirm camera and media library permissions are granted.
- Metro bundler issues: clear cache and reset Metro bundler.

**Section sources**
- [README.md:236-239](file://StegDetect/README.md#L236-L239)
- [api.js:36-46](file://StegDetect/src/services/api.js#L36-L46)

## Conclusion
The AI Steganography Detection App's API integration service provides a robust foundation for image analysis workflows. It leverages Axios for HTTP communication, includes comprehensive error handling, and integrates seamlessly with React Native components for image selection, compression, and result presentation. While the current implementation focuses on core functionality, enhancements such as authentication, rate limiting, retry strategies, and offline handling can be added to meet production requirements.