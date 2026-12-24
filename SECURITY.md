# Data handling in WebNote++ 0.4.9

Use HTTPS and an individual browser profile. Use a separate profile on a shared computer, even if everyone has a separate DSM account. Do not put credentials, session tokens or private configuration files in public issue reports.

- File operations use the DSM File Station API with the current browser session. The package has no persistent service. It does not collect DSM passwords. A DSM request token can remain in sessionStorage for reloading.
- Open tabs deliberately retain drafts offline. Closing a DSM session does not erase browser recovery data. Large drafts can also use IndexedDB. Browser storage is not encrypted by WebNote++. Other applications on the same origin share the browser security boundary.
- Synced sessions use /home/webpad++/sessions. Session sync, drafts and local files are included by default. Change these settings before opening sensitive material. Turning off local copies excludes files without a NAS path, including untitled documents. Saved history, existing copies and transfers already in progress are not revoked.
- Preferences and recorded macros may include literal text. Treat configuration exports as private. Check the source of a configuration before importing it.
- When DSM exposes a username the app checks it before File Station calls. If the username is unavailable, the app must rely on DSM access control and the profile checks for session sync. Keep only one DSM account per browser profile.

Save work before clearing browser site data. Clearing it can affect other applications on the same DSM origin.
