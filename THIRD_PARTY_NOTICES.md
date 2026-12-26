# Third-party notices

## Odoo Community 17.0

- Upstream: https://github.com/odoo/odoo
- Source commit: `79f4eb485e656f5e0cfd397b8da70765e77a0fbd`
- Version: `17.0-20260908`
- License: GNU Lesser General Public License v3.0 (LGPL-3.0)
- Official image: `odoo:17.0@sha256:8779f8157ddcc37b84014c94646073f46fd4ad776b7a5d95fc3b0dc73a24a8fa`
- The image contains the complete upstream source tree. This task does not
  modify, remove or relicense the Odoo source.
- License and copyright files: `third_party/odoo/LICENSE`,
  `third_party/odoo/COPYRIGHT`.

## PostgreSQL 15 (Docker image)

- Upstream: https://www.postgresql.org/
- Image: `postgres:15-alpine@sha256:9b8a3e9df409af98166c2faa940273f65a7a09fe4d5639c12027106aaaf3f8c1`
- License: PostgreSQL License (see the upstream image for the full text).
- The image is pulled from Docker Hub and is not redistributed in this
  repository.

## Python / Debian packages inside the Odoo image

The Odoo image contains Python and Debian packages under their own licenses.
They are not redistributed in this repository; they are part of the official
Odoo image referenced by digest.
