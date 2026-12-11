# Customer360 browser verification

The PNGs in this directory are genuine Chrome captures of a local isolated SQLite run. Files 01–15 cover the 15 workspaces. Files 16–25 follow the persisted account, sales, model and support operations. File 26 shows the mobile check. The stored summary was read again after restarting the process. All records are synthetic.

Reproduce from the departmental folder after starting a fresh isolated instance:

```powershell
node tests/crm-browser.mjs "C:\Program Files\Google\Chrome\Application\chrome.exe" assets/full-crm-evidence http://127.0.0.1:3117
```

Use a dedicated, empty test database for the full replay because it creates named records and expects a newly seeded starting state. The screenshots capture the database-backed application. Earlier release captures remain historical.
