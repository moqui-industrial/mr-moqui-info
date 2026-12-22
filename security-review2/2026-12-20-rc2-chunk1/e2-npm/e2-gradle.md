# Android Gradle dependencies (plan item 3, E2): declared list for a later check

Not resolved here. Resolving needs the Android SDK and Google's Maven repository, which this workspace has neither of,
so this is the plan's fallback: the declared dependencies and how each is fetched, for an advisory check where Gradle
and the SDK run (for example `./gradlew dependencies` plus OSV or Dependabot on the resolved list).

Files read (mr-moqui rc2): `crates/moqui-mobile/gen/android/{build.gradle.kts,app/build.gradle.kts,buildSrc/build.gradle.kts,settings.gradle,gradle/verification-metadata.xml,gradle/wrapper/gradle-wrapper.properties}`, `crates/tauri-plugin-sim-dialer/android/build.gradle.kts`, `crates/tauri-plugin-sim-sms/android/build.gradle.kts`.

## Build tooling

| Item | Version | Source | Note |
| --- | --- | --- | --- |
| Gradle wrapper | 9.6.1 | services.gradle.org | `distributionSha256Sum` set: the download is checked |
| Android Gradle plugin | 9.3.1 | Google Maven | build.gradle.kts:7, buildSrc:21 |
| Kotlin Gradle plugin | 2.2.10 | Maven Central | |
| Google services plugin | 4.4.2 | Google Maven | FCM builds only |
| SDK levels | compileSdk 37, targetSdk 37, minSdk 26 | | minSdk 26 (Android 8.0) is lower than many current security baselines; a reader's call |

## App and plugin dependencies

| Coordinate | Version | Repository | Used for |
| --- | --- | --- | --- |
| org.rustls:rustls-platform-verifier | from crates/moqui-mobile/Cargo.lock | GitHub raw, pinned to commit 1aa6913, group-scoped | TLS verifier's Kotlin half |
| androidx.webkit:webkit | 1.14.0 | Google Maven | |
| androidx.appcompat:appcompat | 1.7.1 | Google Maven | |
| androidx.activity:activity-ktx | 1.10.1 | Google Maven | |
| com.google.android.material:material | 1.12.0 | Google Maven | |
| androidx.lifecycle:lifecycle-process | 2.10.0 | Google Maven | |
| androidx.work:work-runtime | 2.10.1 | Google Maven | app and both SIM plugins |
| androidx.core:core | 1.13.1 | Google Maven | app and both SIM plugins |
| org.unifiedpush.android:connector | 3.3.5 | Maven Central | push without Google |
| com.github.mik3y:usb-serial-for-android | 3.12.0 | JitPack, module-scoped | mesh radio over USB; SHA-256 pinned in verification-metadata.xml |
| androidx.credentials:credentials | 1.6.0 | Google Maven | vault as a Credential Manager provider |
| com.google.firebase:firebase-bom | 33.7.0 (messaging, installations) | Google Maven | FCM builds only |
| test only: junit 4.13.2, androidx.test.ext:junit 1.1.4, androidx.test:runner 1.5.2, espresso-core 3.5.0 | | | not shipped |

## Leads

1. **Dependency verification covers one library.** `verification-metadata.xml` trusts every group except
   `com.github.mik3y` by regex, and `verify-signatures` is false. Everything from Google Maven and Maven Central is taken
   on the repository's word, with no lock file (no `gradle.lockfile` or `--write-locks` output in the tree), so the
   Firebase BOM and plugin versions are pinned but their transitive versions are not recorded. A reader may want a
   Gradle lock file, or full verification metadata, before a release that ships an APK.
2. **JitPack builds from source on demand**, so the pinned hashes are the only check on that artifact; that is in place.
3. **rustls-platform-verifier from a GitHub raw URL** at a fixed commit, scoped to `org.rustls`: pinned, no hash.
