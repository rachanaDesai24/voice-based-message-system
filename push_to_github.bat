@echo off
echo ========================================
echo Push Voice Messaging System to GitHub
echo ========================================
echo.

REM Check if git is installed
git --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Git is not installed!
    echo Please install Git from: https://git-scm.com/download/win
    pause
    exit /b 1
)

echo Git is installed!
echo.

REM Get repository name from user
set /p REPO_NAME="Enter your GitHub repository name (e.g., Voice-Messaging-System): "

if "%REPO_NAME%"=="" (
    echo ERROR: Repository name cannot be empty!
    pause
    exit /b 1
)

echo.
echo Repository: https://github.com/rachanaDesai24/%REPO_NAME%
echo.
echo Step 1: Initializing Git...
git init

echo.
echo Step 2: Adding all files...
git add .

echo.
echo Step 3: Creating first commit...
git commit -m "Initial commit: Voice Messaging System with email integration"

echo.
echo Step 4: Adding remote repository...
git remote remove origin 2>nul
git remote add origin https://github.com/rachanaDesai24/%REPO_NAME%.git

echo.
echo Step 5: Pushing to GitHub...
echo.
echo You will be prompted for credentials:
echo Username: rachanaDesai24
echo Password: Use your Personal Access Token (not your GitHub password)
echo.
echo If you don't have a token, create one at:
echo https://github.com/settings/tokens
echo.
pause

git branch -M main
git push -u origin main

if errorlevel 1 (
    echo.
    echo ========================================
    echo ERROR: Push failed!
    echo ========================================
    echo.
    echo Possible reasons:
    echo 1. Repository doesn't exist on GitHub
    echo 2. Wrong credentials
    echo 3. Need to create Personal Access Token
    echo.
    echo Please:
    echo 1. Create repository at: https://github.com/new
    echo 2. Get token at: https://github.com/settings/tokens
    echo 3. Try again
    echo.
    pause
    exit /b 1
)

echo.
echo ========================================
echo SUCCESS! Project pushed to GitHub!
echo ========================================
echo.
echo Your project is now at:
echo https://github.com/rachanaDesai24/%REPO_NAME%
echo.
echo To update later, use:
echo   git add .
echo   git commit -m "Your message"
echo   git push
echo.
pause
