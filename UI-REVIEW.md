# Interface review —12December2026

Direction: an editorial instrument panel, warm paper and rust/teal trace inks, large serif clock heading, flat rules and compact source disclosures. Graphs show actual commands rather than illustrative performance. The useful action is comparing and exporting a registered condition. Source attribution and scientific limits remain visible.

Observed with the in-app browser: desktop opening;390×844 phone opening, controls, graph and readouts. Found tiny SVG labels on the initial phone design; repaired with a narrower coordinate viewBox and rechecked. No page-level horizontal overflow at390px. The speed slider received an explicit accessible name after AX inspection.

All six pattern options, all four cadence buttons, speed slider Home/ArrowRight, both disclosures, Play/Pause and actual comparison export were exercised. The actual20Hz/1.5m/s/ramp JSON download was independently compared with the saved condition and both traces.5Hz stop and alternating results agreed between arms as expected. No captured console errors in the exercised paths. Native AX exposes the named slider, selection state, graph description, live readout and headings.

Finite playback is user-triggered, pauses on request and stops when the page becomes hidden. There is no autoplay. Viewport overrides were reset. Reduced-motion CSS removes smooth scrolling; no OS emulation or spoken VoiceOver test was performed. No Lighthouse/performance score, exhaustive contrast claim or120-condition visual sweep. The scalar scientific validator covers every recorded command; that is distinct from native UI coverage. Error/retry UI exists but has not yet received a real404browser test.
