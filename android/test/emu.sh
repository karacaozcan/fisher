set -x
adb install -r Bluehook-deneme.apk
adb shell pm grant app.bluehook.deneme android.permission.ACCESS_FINE_LOCATION || true
adb shell pm grant app.bluehook.deneme android.permission.CAMERA || true
adb shell am start -n app.bluehook.deneme/.MainActivity
sleep 45
python3 android/test/emu_test.py || true
adb logcat -d | grep -iE "Bluehook|AndroidRuntime|chromium.*(share|Uncaught)" | tail -60 || true
