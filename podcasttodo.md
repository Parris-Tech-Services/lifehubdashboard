# Podcast Integration TODO

**Decision:** Add if this dashboard remains an active product.
**Topic bank:** personal growth, productivity, health, family, faith, career, technology.

## TODO
- [x] Add the reusable **Josh Podcast Dock** to the global dashboard shell.
- [x] Support section/topic keys and data-driven Spotify episode banks.
- [x] Seed mature topics with about 25 curated episodes.
- [x] One tap selects/loads another episode; persist recent selections and avoid immediate repeats.
- [x] Use Spotify embed/deep links without assuming autoplay.
- [x] Hide/pause for safety-critical, child-only or competing-audio contexts.
- [x] Keep podcast data separate from UI code and easy to refresh.
- [x] Add mobile/a11y tests plus persistence/topic-switching tests.

## Shared direction
Use JoshHub's canonical podcast model rather than maintaining an incompatible player design.

## 19 December · local source verification

Used the JoshHub episode catalogue and launcher with local assets. Tested the launcher and dock in an isolated Chromium page at 360px with the shell script tag, including Enter activation, duplicate and invalid records, reload persistence and media interruption. The multi-topic variant also covers topic switches and child-only markers. Spotify frames were blocked during testing. Live Spotify playback and hosted full-page acceptance remain unverified.
