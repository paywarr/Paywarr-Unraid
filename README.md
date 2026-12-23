<p align="center"><img src="https://raw.githubusercontent.com/paywarr/Paywarr/main/assets/logo.png" alt="Paywarr" width="120"></p>

# Paywarr for Unraid

The Unraid template for [Paywarr](https://github.com/paywarr/Paywarr): subscriptions for your Plex, Jellyfin, Emby or Silo server, built on Paymenter.

## Install

**From Community Applications** (once listed): search for **Paywarr** in the Apps tab and press **Install**.

**By hand**, until then: open the Unraid **Terminal** and run

```bash
curl -fsSL https://raw.githubusercontent.com/paywarr/Paywarr-Unraid/main/templates/paywarr.xml \
  -o /boot/config/plugins/dockerMan/templates-user/my-Paywarr.xml
```

then **Docker → Add Container → Paywarr**.

## First start

1. Set **Address (APP_URL)** to your shop's HTTPS address, e.g. `https://shop.example.com`.
2. Point your reverse proxy at the **Web port** (default 8095).
3. Press **Apply**, open the container's **Console** and type `paywarr-admin`.

SQLite is built in. To use MariaDB, fill in **MariaDB host** and the fields under *Show more settings*.

Back up `/mnt/user/appdata/paywarr/var`: it holds your key and the SQLite database.

## Coming from `ghcr.io/lolles1911/paywarr`?

The template now uses the official image `ghcr.io/paywarr/paywarr:stable` with the same appdata paths. Back up your appdata, then change **Repository** in your container to the new image and press **Apply**. See [version history and migration](https://github.com/paywarr/Paywarr/blob/main/docs/public-version-reset.md).

## Test channels

[Paywarr-Dev](examples/paywarr-dev.xml.example) (`:dev`, port 8097) and [Paywarr-Beta](examples/paywarr-beta.xml.example) (`:beta`, port 8096) are opt-in examples for a **separate** test shop. Never share appdata or a database with your real shop.

## Support

[GitHub Issues](https://github.com/paywarr/Paywarr/issues). Include your Paywarr and Unraid version and redacted logs. Never post passwords, keys or customer data.

## Maintainer checklist for Community Applications

- [ ] Make this repository public.
- [ ] Validate and scan at <https://ca.unraid.net/submit/new> and fix what it reports.
- [ ] Submit, and announce the app only once it is approved.

## License

[MIT](LICENSE).
