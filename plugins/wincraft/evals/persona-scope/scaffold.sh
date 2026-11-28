#!/bin/bash
# Wincraft v0.4.0 · Created 2026-11-27 20:53 -0500 by Damir Mustafic <mactech404@gmail.com> · MIT License
set -e
mkdir -p product/personas
cat > product/personas/P-01-casual-buyer.md <<'P'
---
id: P-01
name: Casual buyer
role: primary
evidence: validated
---
Buys one or two items a month, browses on a phone, wants a fair price and no surprises.
P
cat > product/personas/P-02-power-seller.md <<'P'
---
id: P-02
name: Power seller
role: secondary
evidence: hypothesis
---
Lists dozens of items a week and wants fast bulk tools.
P
