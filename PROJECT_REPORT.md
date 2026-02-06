# 3D QR CODE GENERATOR WITH HYBRID SECURITY

## PROJECT REPORT

---

## 1. INTRODUCTION

### 1.1 Background

Quick Response (QR) codes have become ubiquitous in modern digital communication, enabling rapid data transfer. However, traditional QR codes lack visual appeal and offer no inherent security. This project addresses both limitations by creating a system that combines **3D-styled visually enhanced QR codes** with a **Hybrid Security Model** using **Fernet Encryption** and **Shamir's Secret Sharing**.

### 1.2 Problem Statement

Traditional QR codes present key challenges:
1.  **Visual Monotony**: Black-and-white grids lack aesthetic appeal for branding.
2.  **Security Vulnerability**: A standard QR code is plaintext; anyone who scans it gets the data.
3.  **Key Management**: Storing a single encryption key is risky; if lost, data is lost; if stolen, data is compromised.

### 1.3 Proposed Solution

This project implements a Python-based application that:
-   **Encrypts Data**: Uses Fernet (AES-128) to encrypt the actual secret.
-   **Distributes Keys**: Splits the *decryption key* (not just the data) using Shamir's Secret Sharing.
-   **Visual Enhancement**: Generates "3D" QR codes with gradients and shadows.
-   **Versatile Scanning**: Integrated multi-mode scanner (Camera, File Browse, Manual Path).

---

## 2. OBJECTIVES & OUTCOMES

### 2.1 Primary Objectives

1.  **Hybrid Security Implementation**
    -   Encrypt secrets using Fernet (symmetric encryption).
    -   Split the encryption key into shares using Shamir's Algorithm.
    -   Use cryptographically secure random number generation (`secrets` module).

2.  **3D QR Code Generation**
    -   Implement gradient backgrounds and shadow effects.
    -   Ensure high contrast and scannability (Error Correction Level H).
    -   Support multiple themes: Classic, Blue, Purple, Green, Sunset.

3.  **Versatile Scanning System**
    -   Real-time webcam scanning with auto-capture.
    -   File-based scanning for pre-saved images.
    -   Full feedback loop: Scan -> Decode -> Save Log.

### 2.2 Expected Outcomes

| Outcome | Description |
|---------|-------------|
| **Secure Storage** | Secrets are encrypted; only shares of the key are distributed. |
| **Visual Appeal** | QR codes look premium with 3D depth effects. |
| **Robustness** | System works with/without camera; high fault tolerance. |
| **User Experience** | Interactive CLI with intuitive menu navigation. |

---

## 3. METHODOLOGY

### 3.1 Architecture

The project follows a modular architecture:

```
┌─────────────────────────────────────────────────────────────┐
│                  3D QR Code Application                     │
├───────────────┬──────────────────┬──────────────┬───────────┤
│ Cryptography  │   QR Generation  │   Scanner    │ Interface │
│(encryption.py)│ (qr_generator.py)|   (Main.py)  │ (Main.py) │
│  (shamir.py)  │                  │              │           │
└───────────────┴──────────────────┴──────────────┴───────────┘
```

### 3.2 Security Implementation

#### Step 1: Encryption (Fernet)
The user's secret (e.g., a password) is encrypted using a randomly generated Fernet Key.
-   **Algorithm**: AES-128 in CBC mode with PKCS7 padding.
-   **Result**: A ciphertext string.

#### Step 2: Key Splitting (Shamir's Scheme)
The **Fernet Key** is split, not the ciphertext.
-   **Polynomial Interpolation**: A polynomial $P(x)$ is created where $P(0) = Key$.
-   **Secure Randomness**: Coefficients are generated using Python's `secrets` module (cryptographically strong), replacing the weaker `random` module.
-   **Shares**: Points $(x, P(x))$ are generated and encoded into QR codes.

### 3.3 3D Rendering
-   **Gradients**: Linear color interpolation for background.
-   **Shadows**: Gaussian blurred layers offset from the main data modules.
-   **Optimization**: `box_size=12` and `border=5` ensures readers can detect the code despite visual noise.

### 3.4 Technology Stack

| Component | Library | Version | Purpose |
|-----------|---------|---------|---------|
| Core | Python | 3.x | Logic & Orchestration |
| QR Gen | qrcode | 7.4.2 | QR Matrix Generation |
| Imaging | Pillow | 10.2.0 | Image Manipulation (3D effects) |
| Crypto | cryptography | 46.0.3 | Fernet Encryption |
| Vision | opencv-python | 4.13.0 | Camera & Scanning |
| Decoding | pyzbar | 0.1.9 | QR Code Recognition |

---

## 4. APPLICATION FEATURES

### Mode 1: Single 3D QR Code
-   Generates a standard QR code with 3D effects.
-   **Auto-Verification**: Automatically scans the generated file to ensure readability.

### Mode 2: Secret Sharing (The Core)
1.  User enters a Secret.
2.  System encrypts it -> Outputs **Ciphertext**.
3.  System splits the Key -> Outputs **N QR Shares**.
4.  User must keep the Ciphertext and distribute the QR Shares.

### Mode 3: Reconstruction
-   User provides the **Ciphertext**.
-   User scans/provides **K Shares** (Threshold).
-   System reconstructs the Key -> Decrypts Ciphertext -> Reveals Secret.

### Mode 4: QR Scanner (Enhanced)
A versatile scanner supporting three input methods:
1.  **Camera**: Live video feed scanning.
2.  **Browse**: Interactive file picker for `output/` folder.
3.  **Path**: Manual file path entry.
*   **Logging**: All scans are saved to `output/scanned_qr.txt`.

---

## 5. PROJECT STRUCTURE

```
qr code/
├── venv/                    # Virtual Environment
├── src/
│   ├── encryption.py       # Fernet logic
│   ├── shamir.py           # Secret Sharing logic
│   ├── qr_generator.py     # Visual QR generation
│   ├── main.py             # CLI & App Logic
│   └── doc_generator.py    # Report generator
├── output/                  # Generated files
│   ├── shares/             # QR Shares
│   └── scanned_qr.txt      # Scan Logs
├── report/                  # Generated Documentation
├── requirements.txt         # Dependencies
└── run.py                   # Entry Point
```

---

## 6. RESULTS & CONCLUSION

### 6.1 Performance
-   **Generation**: <1 second for complex 3D QR codes.
-   **Reconstruction**: Instantaneous for standard thresholds (e.g., 3-of-5).
-   **Reliability**: Camera scanner auto-stabilizes to capture clear frames.

### 6.2 Conclusion
This project successfully demonstrates that security and aesthetics can coexist. By combining robust AES encryption with the mathematical elegance of Shamir's Secret Sharing, and wrapping it in a visually engaging 3D QR format, we provide a tool that is both practical for secure data transfer and suitable for modern design requirements.

---

## APPENDICES

### A. Installation
```bash
pip install -r requirements.txt
```

### B. Requirements
```text
qrcode[pil]==7.4.2
Pillow==10.2.0
numpy==2.4.1
opencv-python==4.13.0.90
pyzbar==0.1.9
cryptography==46.0.3
```
