# SimpleC AI-Assisted Compiler & Security IDE

**Developer / Author:** ROHIT KUMAR GUPTA  
**Roll No / Student ID:** 25csb1a74  
**Project:** AI-Assisted Multi-Stage Compiler & Security Remediation IDE (Desktop Application)

---

## Overview

**SimpleC** is an intelligent, offline, privacy-first **Desktop Compiler IDE** and multi-stage security analysis engine. It provides automated lexical, syntactic, semantic, and security vulnerability repair for C and Python source code.

Operating natively via an **Electron desktop shell** connected to an isolated Python IPC backend, SimpleC operates with **zero cloud dependencies** and **no exposed open network ports**—executing all neural repairs locally through **Qwen2.5-Coder** via Ollama.

---

## Table of Contents
1. [Developer Information](#developer-information)
2. [Prerequisites](#prerequisites)
3. [Step 1: Install Python Dependencies](#step-1-install-python-dependencies)
4. [Step 2: Install Local AI Model (Ollama)](#step-2-install-local-ai-model-ollama)
5. [Step 3: Run the Desktop Application](#step-3-run-the-desktop-application)
6. [System Architecture](#system-architecture)
7. [How to Use the System](#how-to-use-the-system)
8. [Compiler Pipeline & Security Gates](#compiler-pipeline--security-gates)
9. [Troubleshooting & FAQ](#troubleshooting--faq)
10. [Static Analysis Boundaries & Policies](#static-analysis-boundaries--policies)

---

## Developer Information

- **Name:** ROHIT KUMAR GUPTA
- **Roll Number:** 25csb1a74
- **Application Architecture:** Native Desktop Electron Application with Subprocess JSON-RPC IPC
- **Repository:** SimpleC AI-Assisted Compiler IDE

---

## Prerequisites

Before starting, ensure the following core tools are installed on your machine and available on your system `PATH`:

| Tool | Minimum Version | Purpose | Installation Guide |
| :--- | :--- | :--- | :--- |
| **Node.js & npm** | 18+ | Native desktop Electron runtime | [nodejs.org](https://nodejs.org/) |
| **Python** | 3.10+ (up to 3.14) | Desktop analysis & repair engine | [python.org](https://www.python.org/downloads/) (enable *"Add Python to PATH"*) |
| **GCC** | 9+ | C code compilation & verification | Windows: MinGW-w64 / MSYS2<br>Ubuntu/Debian: `sudo apt install build-essential`<br>macOS: `xcode-select --install` |
| **Java (JRE/JDK)** | 11+ | ANTLR4 syntax parsing runtime | [Adoptium Temurin](https://adoptium.net/) or `winget install EclipseAdoptium.Temurin.17.JRE` |
| **Ollama** | Latest | Local offline AI inference | [ollama.com](https://ollama.com/download) |

---

## Step 1: Install Python Dependencies

Open a terminal in the project directory (where `requirements.txt` is located) and run:

```bash
pip install -r requirements.txt
```

Core dependencies installed:
- `antlr4-python3-runtime`: Abstract syntax tree generation and grammar validation.
- `psutil`: Process management, execution limits, and green metrics.
- `pytest`: Automated test verification.

---

## Step 2: Install Local AI Model (Ollama)

SimpleC uses a local, privacy-first **Qwen2.5-Coder** model for complex, context-aware code repair and security vulnerability remediation. No external API keys or cloud calls are required.

1. **Start Ollama**:
   - Ensure the Ollama application is active in your system tray (or run `ollama serve` in a background terminal).
2. **Download the Recommended Model**:
   ```bash
   ollama pull qwen2.5-coder:3b
   ```
   *(Note: Systems with 8GB+ GPU VRAM can optionally use `qwen2.5-coder:7b`).*
3. **Verify the Model**:
   ```bash
   ollama list
   ```
   Confirm `qwen2.5-coder:3b` appears in the list.

---

## Step 3: Run the Desktop Application

SimpleC runs exclusively as a native **Desktop Application**.

### Option A: Launch from Source via Electron

1. Install Node dependencies (first time only):
   ```bash
   npm install
   ```

2. Launch the desktop IDE:
   ```bash
   npm start
   ```

### Option B: Run Prebuilt Executable

You can directly run the packaged executable without terminal commands:

```text
dist/win-unpacked/SimpleC AI-Assisted Compiler IDE.exe
```

*(Or use the desktop shortcut created by the installer).*

---

## System Architecture

SimpleC is engineered as a secure, standalone **Desktop Application**:

```
+-------------------------------------------------------------------+
|               SimpleC Desktop Application (Electron)              |
|                                                                   |
|   +-----------------------+           +-----------------------+   |
|   |   Monaco Code Editor  |           | Animated Metrics View |   |
|   +-----------------------+           +-----------------------+   |
|   | Side-by-Side Diff     |           | AI Manipulation Cards |   |
|   +-----------------------+           +-----------------------+   |
+---------------------------------+---------------------------------+
                                  |
               Context Bridge (preload.js) via IPC
                                  |
                                  v
+-------------------------------------------------------------------+
|               Python Desktop IPC Engine (backend_ipc.py)          |
|                                                                   |
|   - Multi-Stage Compiler Pipeline (Lexical, Syntax, Semantic)     |
|   - Security & Adversarial Taint Analysis (CWE-676, Injection)    |
|   - Deterministic Rule Engine + Local Qwen2.5-Coder Repair        |
|   - Green Compiler Energy & Code Quality Scoring                  |
+-------------------------------------------------------------------+
                                  |
                          Direct Local Call
                                  v
+-------------------------------------------------------------------+
|                      Local Ollama AI Runtime                      |
|                  Model: qwen2.5-coder:3b / 7b                     |
+-------------------------------------------------------------------+
```

- **Zero Open Ports**: Does not listen on any network socket or localhost port. All communications flow through internal, bidirectional JSON-RPC IPC streams.
- **Privacy-First**: Zero code leaves your computer. All AST analysis, compilation, and neural inference occur locally.

---

## How to Use the System

1. **Load or Write Code**:
   - Write or paste C / Python source code into the editor on the left.
   - Or pick any pre-built scenario from the **Examples** menu (e.g. syntax errors, prompt injection tests, memory safety bugs).
2. **Execute Analysis & Automated Repair**:
   - Click the green **Run Program** button.
   - The tiered compilation pipeline executes:
     1. **Lexical Analysis**: Token validation and invalid character detection.
     2. **Syntax Parsing**: Full ANTLR4 grammar tree parsing.
     3. **Semantic Analysis**: Symbol resolution, scope auditing, type safety.
     4. **Security & Agent-Security Gate**: Scans for prompt injection attacks, secrets/tokens, memory leaks, and buffer overflows.
     5. **Remediation & Repair Engine**: Applies deterministic rule-based fixes first, escalating to local Qwen2.5-Coder if context repair is needed.
     6. **Green Metrics & Code Quality Scoring**: Computes energy footprint and quality scores.
3. **Security Review Dialog**:
   - If high-risk constructs or adversarial agent instructions are detected, a safety confirmation dialog pops up. Click **Approve** to proceed.
4. **Inspect Results Screen**:
   - The results overlay displays:
     - **4 Core Code Quality Metrics**:
       - *Overall Code Quality %* `[COMBINED]`
       - *Optimal Code %* `[HEURISTIC]`
       - *Poor Code %* `[INVERSE Q]`
       - *Vulnerability Risk %* `[RISK INDEX]`
       *(Featuring synchronized animated vertical gradient bars)*
     - **Active Defects Found**: Categorized breakdown with severity badges and detailed explanations.
     - **Side-by-Side Diff**: Review proposed repair vs. original code.
   - Click **Apply Patch** to update your editor with the verified fix, or **Reject Patch** to discard.

---

## Compiler Pipeline & Security Gates

SimpleC enforces a strict multi-tier verification process:
- **Deterministic Fixes First**: Common syntax slips (missing semicolons, unmatched parentheses, simple typos) are resolved instantaneously using deterministic AST transformations.
- **Context-Aware Neural Escalation**: Semantic defects and complex control-flow issues escalate to **Qwen2.5-Coder** running locally in Ollama.
- **Attack Corpus Isolation**: Adversarial manipulation attempts (prompt injection, memory poisoning, credential leakage, cascading hallucinations) are isolated via `compiler/attack_corpus_resolver.py`, neutralising directives and securing the generated repair.
- **Green Metrics Engine**: Evaluates CPU cycles, memory allocation, and compilation energy efficiency, producing a normalized score out of 100.

---

## Troubleshooting & FAQ

- **"Ollama service unavailable"**:
  Ensure Ollama is running (`ollama serve` in a terminal or check your system tray). Run `ollama pull qwen2.5-coder:3b`.
- **"GCC not found"**:
  Verify GCC is installed and on your PATH by running `gcc --version` in a fresh terminal.
- **"Java not found"**:
  Verify Java is installed and on your PATH by running `java -version`.
- **"Electron fails to launch or npm start error"**:
  Ensure Node.js is installed (`node -v`) and run `npm install` inside the project folder.

---

## Static Analysis Boundaries & Policies

### 1. SEC-01 Integer Overflow: Inter-Statement Dataflow Limitations
- **Current Capability**: The SEC-01 static rule analyzer inspects AST expression trees within declaration initializers and assignment statements. It evaluates constant expressions (e.g., `2147483647 + 1`), detects missing widening casts before promotion (e.g., `(long long)(a + b)`), and catches constant boundary violations.
- **Documented Boundary**: For sequential statements such as:
  ```c
  int x = 2147483647;
  x += 1;
  ```
  The constant evaluator does not maintain an inter-statement abstract interpretation domain across subsequent compound assignment operators (`+=`, `-=`).

### 2. Unsigned Integer Arithmetic & Overflow Policy
- **C Standard Definition**: Per ISO/IEC 9899:1999 (C99) §6.2.5, paragraph 9, unsigned arithmetic does not overflow (it wraps modulo $2^N$).
- **Engine Policy**:
  - Signed integer overflow is undefined behavior (UB) in C: classified as **CONFIRMED / HIGH**.
  - Unsigned modular wraparound is defined behavior, but can cause buffer underflows in boundary checks: classified as **POSSIBLE / MEDIUM**.
