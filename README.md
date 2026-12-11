# Paywarr Unraid

Staging repository for the Paywarr Unraid Community Applications template. Not ready for CA submission. The existing stable installation remains documented in the [main repository](https://github.com/paywarr/Paywarr). New image references must be verified before publication.

## Staged beta template (not released)

`templates/paywarr-beta.xml` targets `ghcr.io/paywarr/paywarr:beta`, container Paywarr-Beta, port 8096, and `/mnt/user/appdata/paywarr-beta/{var,public,logs}`. SQLite is the default; optional MariaDB uses separate database/user paywarr_beta. Never point it at production database/appdata. This repository remains private and the beta image is not verified or published yet. Do not submit the template to Community Applications until registry pull and actual Unraid installation are validated.
