# Paša Berber: form backend (Google Apps Script)

`Code.gs` receives both website forms and does two things for every submission:

1. writes a row to the Google Sheet: tab **Rezervacije** (booking form) or **Poruke** (Kontakt form)
2. sends one branded notification email (Serbian, light theme, gold accent)

The forms also open WhatsApp on the visitor's phone with the same message. The script is the record and the notification.

## Deploy (in this order)

1. Create a Google Sheet (e.g. "Paša Berber, upiti"). Open it, then **Extensions > Apps Script**.
2. Replace everything in `Code.gs` with this folder's `Code.gs`.
3. Set `NOTIFY_TO` to **your own** email address for testing.
4. Optional: paste the Sheet's link into `SHEET_URL`, so every email links to the full list.
5. **Deploy > New deployment > Web app**. Execute as **Me**, access **Anyone**. Approve the permissions.
6. Copy the `/exec` URL into `const ENDPOINT = '...'` at the top of the site's `main.js`, then push.
7. Send a test booking and a test message from the live site. Check the email and the Sheet.

## Go live

Change `NOTIFY_TO` to `pashaberberin@gmail.com`, then **Deploy > Manage deployments > edit (pencil) > Version: New version > Deploy**.

Editing the script alone does nothing to the live URL. Every change needs a new version.

## Fields the site sends (GET, URL params)

| Param | Booking | Message |
|---|---|---|
| `kind` | `rezervacija` | `poruka` |
| `ime`, `telefon` | yes | yes |
| `kategorija`, `usluge`, `okvirna_cena`, `okvirno_trajanje`, `dan`, `vreme` | yes | no |
| `poruka`, `stranica`, `vreme_slanja` | yes | yes |

## Known limits

- The site sends with `no-cors`, so the browser cannot read the reply. The thank-you screen shows whether or not the email actually went out. Test after every deploy.
- A free Gmail account can send 100 emails a day, which is plenty for a salon.
