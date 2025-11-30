[app]

# Application title
title = JARVIS OS

# Package name
package.name = jarvismobile

# Package domain
package.domain = com.jarvis

# Source code directory
source.dir = .

# Source files to include
source.include_exts = py,png,jpg,kv,atlas,json

# Version
version = 1.0.0

# Requirements
requirements = python3,kivy==2.3.0,kivymd==1.2.0,requests,pillow,android

# Application icon
icon.filename = assets/logo.png

# Presplash background color
presplash.color = #0A1929

# Supported orientations
orientation = portrait

# Android permissions
android.permissions = INTERNET,RECORD_AUDIO,WRITE_EXTERNAL_STORAGE,READ_EXTERNAL_STORAGE

# Android API
android.api = 31
android.minapi = 21
android.ndk = 25b
android.accept_sdk_license = True

# Android archs
android.archs = arm64-v8a,armeabi-v7a

# Fullscreen
fullscreen = 0

# Launcher name
android.launcher_name = JARVIS

[buildozer]

# Log level
log_level = 2

# Display warning for root
warn_on_root = 1