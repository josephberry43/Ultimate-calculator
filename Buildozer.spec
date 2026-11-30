[app]

android.accept_sdk_license = True

title = Ultimate Calculator
package.name = ultimatecalculator
package.domain = com.jojo

source.dir = .
source.include_exts = py,kv,png,jpg,atlas
version = 1.0

requirements = python3,kivy

orientation = portrait
fullscreen = 0

android.minapi = 23
android.api = 35
android.archs = arm64-v8a
android.ndk = 27b

[buildozer]
log_level = 2