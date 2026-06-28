# Getting Started

<cite>
**Referenced Files in This Document**
- [README.md](file://README.md)
- [package.json](file://package.json)
- [app.json](file://app.json)
- [App.js](file://App.js)
- [src/constants/config.js](file://src/constants/config.js)
- [src/constants/colors.js](file://src/constants/colors.js)
- [src/hooks/useTheme.js](file://src/hooks/useTheme.js)
- [src/hooks/useImagePicker.js](file://src/hooks/useImagePicker.js)
- [src/utils/imageCompression.js](file://src/utils/imageCompression.js)
- [src/services/api.js](file://src/services/api.js)
- [src/screens/HomeScreen.js](file://src/screens/HomeScreen.js)
- [babel.config.js](file://babel.config.js)
</cite>

## Table of Contents
1. [Introduction](#introduction)
2. [Prerequisites](#prerequisites)
3. [Installation](#installation)
4. [Development Environment Setup](#development-environment-setup)
5. [First Run](#first-run)
6. [Initial Project Structure Walkthrough](#initial-project-structure-walkthrough)
7. [Basic Usage Examples](#basic-usage-examples)
8. [Running on Devices vs Emulators](#running-on-devices-vs-emulators)
9. [Common Setup Issues and Troubleshooting](#common-setup-issues-and-troubleshooting)
10. [Architecture Overview](#architecture-overview)
11. [Performance Considerations](#performance-considerations)
12. [Conclusion](#conclusion)

## Introduction
This guide helps you set up and run the AI Steganography Detection App (React Native with Expo). The app detects whether an image contains hidden data (steganography) using an AI backend API. It supports uploading images from the gallery or camera, analyzing them, displaying results with confidence scores, maintaining scan history, and toggling between dark and light themes.

## Prerequisites
Before installing the app, ensure your system meets the following requirements:

- Operating systems:
  - Windows
  - macOS
  - Linux
- Node.js: Version 16 or higher
- Package manager: npm or yarn
- Expo CLI: Install globally using npm
- Platform-specific tools:
  - iOS Simulator (macOS only)
  - Android Emulator or Android Studio AVD
- Optional: Physical device for testing camera and real-world scenarios

These requirements are derived from the project’s documentation and configuration.

**Section sources**
- [README.md:58-65](file://README.md#L58-L65)
- [package.json:11-27](file://package.json#L11-L27)

## Installation
Follow these steps to install the app on Windows, macOS, or Linux:

1. Navigate to the project directory:
   - Open a terminal or command prompt and run:
     - Windows: `cd StegDetect`
     - macOS/Linux: `cd StegDetect`

2. Install dependencies:
   - Run: `npm install`

3. Configure the backend API endpoint:
   - Edit `src/constants/config.js` and update the `BASE_URL` to point to your backend API. For physical devices, use your computer’s IP address instead of localhost.

Notes:
- The project uses Expo and React Native with specific versions pinned in dependencies.
- The app expects a backend API with a `/predict` endpoint that accepts multipart/form-data with an image field.

**Section sources**
- [README.md:66-86](file://README.md#L66-L86)
- [src/constants/config.js:4-20](file://src/constants/config.js#L4-L20)
- [package.json:11-27](file://package.json#L11-L27)

## Development Environment Setup
Set up your development environment to run the app locally:

- Install Expo CLI globally:
  - Run: `npm install -g expo-cli`

- Start the development server:
  - Run: `npx expo start`

- Run on Android:
  - Run: `npx expo start --android`

- Run on iOS (macOS only):
  - Run: `npx expo start --ios`

- Run on web:
  - Run: `npx expo start --web`

- Install the Expo Go app on your physical device:
  - Download from the App Store (iOS) or Google Play Store (Android).
  - Scan the QR code shown in the terminal to connect.

- Configure emulators:
  - Android: Use Android Studio AVD or Genymotion.
  - iOS: Use Xcode Simulator on macOS.

Permissions and plugins:
- The app requests camera and photo library permissions automatically.
- Plugins configured include camera, image picker, and media library.

**Section sources**
- [README.md:87-107](file://README.md#L87-L107)
- [app.json:17-58](file://app.json#L17-L58)

## First Run
After completing installation and configuration:

1. Start the development server:
   - `npx expo start`

2. Open the app:
   - On macOS: Press `i` to open iOS Simulator.
   - On Windows/Linux: Press `a` to open Android Emulator.
   - On a physical device: Install Expo Go and scan the QR code.

3. Initial screens:
   - Home Screen: Upload image, view history, toggle theme.
   - Image Preview Screen: Review selected image and analyze.
   - Result Screen: See prediction and confidence score.
   - History Screen: View previous scans.

4. Verify API connectivity:
   - Ensure your backend API is running and accessible.
   - Confirm `BASE_URL` points to the correct IP address for physical devices.

**Section sources**
- [README.md:87-107](file://README.md#L87-L107)
- [src/screens/HomeScreen.js:23-140](file://src/screens/HomeScreen.js#L23-L140)
- [src/services/api.js:94-105](file://src/services/api.js#L94-L105)

## Initial Project Structure Walkthrough
The project follows a modular structure organized by features:

- Root files:
  - `package.json`: Dependencies and scripts
  - `app.json`: Expo configuration (permissions, plugins, icons)
  - `babel.config.js`: Babel preset for Expo
  - `App.js`: Entry point with navigation and theme management

- Source structure:
  - `src/components/`: Reusable UI components (Button, LoadingSpinner, ResultCard, HistoryItem, ThemeToggle)
  - `src/screens/`: Screen components (HomeScreen, ImagePreviewScreen, ResultScreen, HistoryScreen)
  - `src/services/`: API client and storage utilities (api.js, storage.js)
  - `src/hooks/`: Custom hooks (useTheme.js, useImagePicker.js)
  - `src/utils/`: Utility functions (imageCompression.js)
  - `src/constants/`: Configuration and color definitions (config.js, colors.js)

Key entry points:
- `App.js` sets up navigation and passes theme and image picker props to screens.
- `src/constants/config.js` centralizes API, image, and app settings.
- `src/constants/colors.js` defines light and dark theme palettes.

**Section sources**
- [README.md:25-56](file://README.md#L25-L56)
- [App.js:23-101](file://App.js#L23-L101)
- [src/constants/config.js:1-62](file://src/constants/config.js#L1-L62)
- [src/constants/colors.js:1-93](file://src/constants/colors.js#L1-L93)

## Basic Usage Examples
Perform typical tasks with the app:

- Upload an image:
  - From Home Screen, tap “Upload Image” and choose either “Take Photo” or “Choose from Gallery”.

- Analyze an image:
  - After selecting an image, navigate to the preview screen and tap “Analyze Image”.

- View results:
  - On the Result Screen, see the prediction (“Normal Image” or “Stego Image Detected”) and confidence score.

- Manage history:
  - From Home Screen, tap “View History” to see previous scans and clear history if needed.

- Toggle theme:
  - Use the Theme Toggle in the Home Screen to switch between light and dark modes.

- Share results:
  - Use the Share Result option on the Result Screen to export analysis results.

**Section sources**
- [src/screens/HomeScreen.js:23-140](file://src/screens/HomeScreen.js#L23-L140)
- [src/hooks/useImagePicker.js:16-160](file://src/hooks/useImagePicker.js#L16-L160)
- [src/services/api.js:55-88](file://src/services/api.js#L55-L88)

## Running on Devices vs Emulators
- Emulators:
  - Android: Use Android Studio AVD or Genymotion.
  - iOS: Use Xcode Simulator on macOS.

- Physical devices:
  - Install Expo Go from the App Store or Google Play Store.
  - Scan the QR code from the terminal to connect.

- Network considerations:
  - For physical devices, ensure the backend API is reachable using your computer’s IP address instead of localhost.

- Permissions:
  - Camera and photo library permissions are requested automatically when needed.

**Section sources**
- [README.md:60-65](file://README.md#L60-L65)
- [README.md:104-107](file://README.md#L104-L107)
- [app.json:17-34](file://app.json#L17-L34)

## Common Setup Issues and Troubleshooting
Metro bundler issues:
- Clear cache and restart:
  - `npx expo start --clear`

Reset cache:
- Reset Metro cache:
  - `npx expo start --reset-cache`

iOS build issues:
- Install CocoaPods dependencies (macOS only):
  - `cd ios && pod install && cd ..`

API connection issues:
- Ensure the backend API is running.
- Verify `BASE_URL` uses the correct IP address (not localhost) for physical devices.
- Confirm both devices are on the same network.

Additional tips:
- If the app crashes on startup, check for missing permissions or incorrect configuration values.
- For Android, ensure storage permissions are granted if saving images to the gallery.

**Section sources**
- [README.md:219-240](file://README.md#L219-L240)
- [src/constants/config.js:4-20](file://src/constants/config.js#L4-L20)

## Architecture Overview
High-level architecture of the app:

```mermaid
graph TB
App["App.js<br/>Navigation Container"] --> Home["HomeScreen.js<br/>Upload & History"]
App --> Preview["ImagePreviewScreen.js<br/>Preview & Analyze"]
App --> Result["ResultScreen.js<br/>Prediction & Confidence"]
App --> History["HistoryScreen.js<br/>Scan History"]
Home --> Picker["useImagePicker.js<br/>Gallery/Camera"]
Preview --> Compress["imageCompression.js<br/>Resize & Compress"]
Result --> API["api.js<br/>Axios Client"]
API --> Config["config.js<br/>BASE_URL, ENDPOINTS"]
App --> Theme["useTheme.js<br/>Theme Management"]
Theme --> Colors["colors.js<br/>Light/Dark Colors"]
```

**Diagram sources**
- [App.js:23-101](file://App.js#L23-L101)
- [src/screens/HomeScreen.js:23-140](file://src/screens/HomeScreen.js#L23-L140)
- [src/hooks/useImagePicker.js:16-160](file://src/hooks/useImagePicker.js#L16-L160)
- [src/utils/imageCompression.js:9-136](file://src/utils/imageCompression.js#L9-L136)
- [src/services/api.js:55-116](file://src/services/api.js#L55-L116)
- [src/constants/config.js:4-62](file://src/constants/config.js#L4-L62)
- [src/hooks/useTheme.js:16-79](file://src/hooks/useTheme.js#L16-L79)
- [src/constants/colors.js:1-93](file://src/constants/colors.js#L1-L93)

## Performance Considerations
- Image compression:
  - Images are resized and compressed before upload to reduce payload size and improve API response times.
  - Thumbnails are generated for efficient history display.

- API timeouts:
  - Requests include a configurable timeout to prevent hanging connections.

- Theme rendering:
  - Theme switching is handled efficiently with stored preferences to minimize re-renders.

- Recommendations:
  - Keep image dimensions within configured limits.
  - Monitor network conditions for reliable API communication.

**Section sources**
- [src/utils/imageCompression.js:9-136](file://src/utils/imageCompression.js#L9-L136)
- [src/constants/config.js:15-20](file://src/constants/config.js#L15-L20)
- [src/hooks/useTheme.js:25-44](file://src/hooks/useTheme.js#L25-L44)

## Conclusion
You now have the essential steps to install, configure, and run the AI Steganography Detection App. Ensure your backend API is ready, configure the base URL, and use Expo CLI to launch the app on emulators or physical devices. Explore the screens, analyze images, and manage your scan history. If you encounter issues, use the troubleshooting steps to resolve common problems.