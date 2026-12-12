# MixeLabs Android app

Capacitor shell that opens https://app.mixelabs.com, so every website update is in the app at once.
Inside the app the site shows its phone screens (welcome, email-code sign in, setup, Home / Wallet / Me tabs).

- Share-to-submit: Share a TikTok / Instagram / YouTube link → MixeLabs → pick the campaign → Submit.
- Push notifications: needs the `GOOGLE_SERVICES_JSON` repo secret (Firebase, package `com.mixelabs.app`).
- Icons and splash are drawn in CI by `tools/make_icons.py`.

Build: every push to `main` runs GitHub Actions and puts `MixeLabs.apk` on the `builds` branch.
