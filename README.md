# netinetiplay.com

The website of Neti Neti: a front page, the privacy policy its games link to, and a page for parents (`/harmonini/`: linked from nowhere and `noindex` until Harmonini is released). Plain HTML and CSS in `public/`, no build step.

- **Deploy:** every push to `main` runs `scripts/check.py`, then deploys to the Cloudflare Worker `netinetiplay-com`.
- **Cloudflare settings:** `scripts/cloudflare.py` shows what differs, `--apply` sets it.
- **Look at it here:** `python3 -m http.server -d public`

`/privacy/` is linked from inside the games and from Google Play: never move or remove that address. A new game gets its own part under
"Each game", and the policy is changed before a version that handles data differently comes out.

The Neti Neti name and logo are not free to use.

The token for the settings script is on the owner's laptop only (`~/.config/netinetiplay-cloudflare-token`; the same one is the repository's
deploy secret). Mail to hey@netinetiplay.com is forwarded by Cloudflare Email Routing.
