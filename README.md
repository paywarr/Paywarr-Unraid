# Paywarr for Unraid

Official Docker template repository for [Paywarr](https://github.com/paywarr/Paywarr). Community Applications submission is being prepared; this is not yet a catalog approval.

## Channels

| Template | Image | Host port | Appdata |
|---|---|---|---|
| Paywarr (catalog candidate) | ghcr.io/paywarr/paywarr:latest | 8095 | /mnt/user/appdata/paywarr |
| [Paywarr-Dev](examples/paywarr-dev.xml.example) | ghcr.io/paywarr/paywarr:dev | 8097 | /mnt/user/appdata/paywarr-dev |
| [Paywarr-Beta](examples/paywarr-beta.xml.example) | ghcr.io/paywarr/paywarr:beta | 8096 | /mnt/user/appdata/paywarr-beta |

The catalog candidate targets the official public 1.0 stable registry while preserving persistent paths. Do not merge this transition or install from the new stable registry until the 1.0.0 image, stable/latest alias digest and upgrade path are verified. Existing legacy users must migrate manually with a tested backup. Dev is publicly pullable for AMD64 as of 2026-12-12; Beta is planned, not yet published. The test templates are opt-in examples, not entries for the initial CA scan. They can be copied to Unraid's templates-user directory with an .xml filename once the corresponding channel is available.

## Install

Until the dedicated template repository is public and the app is approved in CA, follow the [manual stable install guide](https://github.com/paywarr/Paywarr#install). Set APP_URL to the HTTPS shop address and map the web port to a trusted reverse proxy. SQLite is the default. MariaDB is optional; use a separate database/user for each test channel. On first startup, run paywarr-admin from the container console and choose the Admin role.

Never share appdata, the database or production credentials between channels. Keep the matching database, APP_KEY, uploads and previous image for recovery. See the [Docker guide](https://github.com/paywarr/Paywarr/tree/main/docker) and use only content you are authorized to share.

## Support

[Issues](https://github.com/paywarr/Paywarr/issues) for bugs and feature requests. Provide version, Unraid version, database type and redacted logs. Never include secrets or customer data.

## Maintainer release checklist

- [ ] Verify public stable image, digest, AMD64, and clean install/upgrade on an actual Unraid test host.
- [ ] Verify provider, payment and restore behavior according to the product release gates.
- [ ] Verify CI, template paths/ports, HTTPS setup, icon and support links.
- [ ] Make this repository public only after reviewing its contents and intended catalog scope.
- [ ] Run Validate and Scan at https://ca.unraid.net/submit/new and resolve portal findings.
- [ ] Submit and await Community Apps approval. Do not list the app as available before approval.

The root license and ca_profile.xml are provided for submission. See the [CA submission requirements](https://ca.unraid.net/submit/help) and [repository XML format](https://ca.unraid.net/submit/help/repository-xml).

## License

[MIT](LICENSE).
