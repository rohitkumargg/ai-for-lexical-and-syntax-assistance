================================================================================
           SimpleC AI-Assisted Compiler & Security IDE
================================================================================
Developer: ROHIT KUMAR GUPTA
Roll No:   25csb1a74
Platform:  Native Electron Desktop Application
================================================================================

Welcome to SimpleC! This guide walks you through setting up and running the
desktop application on your machine.


--------------------------------------------------------------------------------
TABLE OF CONTENTS
--------------------------------------------------------------------------------
1. System Requirements & Prerequisites
2. Step 1: Install Python Dependencies
3. Step 2: Install and Set Up the Local AI Model (Ollama)
4. Step 3: Run the Desktop Application
5. How to Use the System (Quick Tour)
6. Troubleshooting & Common Issues


================================================================================
1. SYSTEM REQUIREMENTS & PREREQUISITES
================================================================================

Ensure you have the following tools installed and available on your PATH:

1. Node.js & npm (v18 or higher)
   - Download: https://nodejs.org/
   - Verify in terminal:
       node --version
       npm --version

2. Python 3.10, 3.11, 3.12, 3.13, or 3.14
   - Download: https://www.python.org/downloads/
   - Note: On Windows, check "Add Python to PATH" during installation.
   - Verify in terminal:
       python --version

3. GCC (GNU Compiler Collection)
   - Required for native C compilation and verification.
   - Windows: Install MinGW-w64 (via MSYS2 or WinLibs)
   - Linux: sudo apt install build-essential
   - macOS: xcode-select --install
   - Verify in terminal:
       gcc --version

4. Java Runtime (JRE / JDK 11 or higher)
   - Required for the ANTLR4 syntax parsing runtime.
   - Windows: https://adoptium.net/ or winget install EclipseAdoptium.Temurin.17.JRE
   - Linux: sudo apt install default-jre
   - macOS: brew install openjdk
   - Verify in terminal:
       java -version

5. Ollama (Local AI Model Runner)
   - Runs local neural code repair models completely offline and securely.
   - Download from: https://ollama.com/download
   - Verify in terminal:
       ollama --version


================================================================================
2. STEP 1: INSTALL PYTHON DEPENDENCIES
================================================================================

Open a terminal in the project folder and run:

    pip install -r requirements.txt

Core packages installed:
  - antlr4-python3-runtime (Syntax tree parsing)
  - psutil (System metrics & process management)
  - pytest (Automated verification)


================================================================================
3. STEP 2: INSTALL AND SET UP THE LOCAL AI MODEL (OLLAMA)
================================================================================

SimpleC uses a local, privacy-first Qwen2.5-Coder model for intelligent code
repair and security remediation. No API keys or cloud connections are required.

1. Ensure Ollama is running:
   - On Windows/macOS: Make sure Ollama is running in your system tray.
   - On Linux: Run `ollama serve` in a background terminal.

2. Pull the recommended model:
   Open a terminal and run:

       ollama pull qwen2.5-coder:3b

   (Note: If you have a dedicated GPU with 8GB+ VRAM, you can optionally pull
   `qwen2.5-coder:7b` instead. The system automatically detects and uses it.)

3. Verify the model is ready:
   Run:
       ollama list
   Confirm `qwen2.5-coder:3b` appears in the list.


================================================================================
4. STEP 3: RUN THE DESKTOP APPLICATION
================================================================================

SimpleC is a standalone desktop application.

METHOD 1: Run via npm (Electron)
---------------------------------
1. In the project root directory, install dependencies:
       npm install

2. Launch the application:
       npm start

METHOD 2: Run Prebuilt Executable
---------------------------------
Double-click:
    dist/win-unpacked/SimpleC AI-Assisted Compiler IDE.exe


================================================================================
5. HOW TO USE THE SYSTEM (QUICK TOUR)
================================================================================

1. Loading or Writing Code:
   - Use the code editor on the left to write or paste C or Python source code.
   - Or click the "Examples" dropdown at the top to load pre-configured test
     cases (e.g., syntax errors, security vulnerabilities, or agent attacks).

2. Running Analysis & Automated Repair:
   - Click the green "Run Program" button.
   - The tiered compilation pipeline executes automatically:
       [1] Lexical Analysis   -> Scans tokens & invalid characters.
       [2] Syntax Parsing     -> Parses grammar AST via ANTLR4.
       [3] Semantic Analysis  -> Checks types, variable scopes & symbols.
       [4] Security Gate      -> Detects buffer overflows, prompt injection,
                                 leaked credentials, and exploits.
       [5] Repair Engine      -> Proposes verified fixes (deterministic rules
                                 first, escalates to local Qwen when needed).
       [6] Green Metrics      -> Measures execution efficiency and score.

3. Security Review Gate:
   - If the code contains high-risk operations, adversarial comments, or
     credentials, a "Security Review" dialog appears for safety.
   - Click "Approve" to permit the pipeline to proceed with execution/repair.

4. Results & Proposed Repair Screen:
   - When analysis completes, the Results Screen opens displaying:
       * 4 Core Code Quality Metrics:
           - Overall Code Quality % [COMBINED]
           - Optimal Code % [HEURISTIC]
           - Poor Code % [INVERSE Q]
           - Vulnerability Risk % [RISK INDEX]
         (with color-coded vertical animated indicator bars)
       * Active Defects Found with detailed descriptions & line numbers.
       * Side-by-side Diff showing original code vs. proposed safe repair.
   - Click "Apply Patch" to insert the verified fix back into the editor,
     or "Reject Patch" to keep the original code.


================================================================================
6. TROUBLESHOOTING & COMMON ISSUES
================================================================================

Problem: "Ollama service unavailable" or AI repairs not generating.
Solution:
  - Check that Ollama is running: open http://127.0.0.1:11434 in your browser.
    It should say "Ollama is running".
  - Verify you pulled the model by running `ollama list` in terminal.
  - Pull the model if missing: `ollama pull qwen2.5-coder:3b`.

Problem: "GCC not found" or compilation step fails.
Solution:
  - Make sure `gcc` is installed and added to your system environment PATH.
  - Test by opening a new terminal and typing `gcc --version`.

Problem: "Java runtime not detected" or syntax parser errors.
Solution:
  - Install Java (JRE/JDK 11+) and ensure `java` is in your PATH.
  - Test with `java -version`.

Problem: "Electron failed to start"
Solution:
  - Ensure Node.js is installed (`node -v`) and run `npm install`.


================================================================================
Developer: ROHIT KUMAR GUPTA (25csb1a74)
For further architecture documentation, see: docs/ARCHITECTURE.md
================================================================================
