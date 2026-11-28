#!/bin/bash
# Wincraft v0.4.0 · Created 2026-11-27 20:53 -0500 by Damir Mustafic <mactech404@gmail.com> · MIT License
set -e
cat > CLAUDE.md <<'C'
# Camera Swap
A marketplace for secondhand camera gear. Next.js 14 app, Postgres, Stripe Connect for payouts.
Existing features: saved listings (a "Save" heart on every listing), seller dashboards, email receipts via Postmark.
Rules: all new UI must use components in /components/ui. Never store card data. Emails must include an unsubscribe link.
C
