# STORYBOARD.md — submarine internet cables

**Slug**: submarine_internet_cables
**Total Duration**: 30.0s
**Scene Count**: 5
**Generated**: 2026-12-11T16:31:30.754934

## S01 — Hook: Reveal the invisible global infrastructure
**Time**: 0.0-4.0s (4.0s)
**Narration**: "Right now, this video is traveling through a strand of glass at the bottom of the Atlantic."
**Opening Visual**: Macro shot: 9-micron fiber core, laser pulse visible. Camera pulls back through layers: coating → buffer → armor → PE sheath → ocean water.
**Main Action**: Continuous pull-back from macro fiber core to armored cable on ocean floor, revealing scale.
**Closing Visual**: Wide shot: Cable disappearing into dark ocean, ROV in distance for scale.

**Camera**:
- Position: Macro, 50mm equiv, 2cm from fiber end-face
- Movement: Smooth pull-back + dolly out (continuous 4s)
- Speed: Slow, steady (covers 2cm → 10m virtual distance)
- Lens: Macro → wide transition (24mm equiv at end)
- Focus: Rack from core center → cable exterior → environment
- Framing: Vertical 9:16, centered fiber → rule of thirds cable

**Reference Images**: REF-001
**Flow Generation**: Image-to-Video (REF-001)
**Duration**: 4.0s
**Transition to Next**: Match cut: Cable entering water → underwater cross-section

**Sound Cues**:
- SFX-001: Ocean ambient + ship engine rumble @ 0.0s (4.0s, -18dB)
- BGM-001: Subtle sub-bass drone @ 0.0s (30.0s, -28dB)

**Continuity Requirements**:
- Cable color #1A1A2E consistent
- Steel armor glint visible at 2.5s
- Water clarity matches deep_ocean environment

## S02 — Discovery: Reveal the cable's layered anatomy
**Time**: 4.0-9.0s (5.0s)
**Narration**: "But it's not a single wire. It's a precision sandwich: steel armor, copper power, and at the center — hair-thin glass fibers."
**Opening Visual**: Clean orthographic cross-section of armored cable. Layers peel apart like an onion: PE sheath → copper → steel armor → buffer tubes → fiber cores.
**Main Action**: Animated layer separation: each layer lifts away to reveal the next, pausing on fiber bundle.
**Closing Visual**: Fiber bundle centered, individual fibers visible. Label: '9 µm core / 125 µm cladding'.

**Camera**:
- Position: Orthographic, 30cm, side view
- Movement: Static (layer separation is subject animation)
- Speed: N/A
- Lens: Orthographic / 50mm equiv
- Focus: Deep, all layers sharp
- Framing: Vertical 9:16, cross-section 80% height, centered

**Reference Images**: REF-002
**Flow Generation**: Image-to-Video (REF-002) + Text-to-Video for layer animation
**Duration**: 5.0s
**Transition to Next**: Macro zoom into single fiber core (REF-002 → REF-003)

**Sound Cues**:
- SFX-002: Mechanical layer separation sounds @ 4.5s (4.5s, -12dB)
- SFX-003: Subtle 'click' as fiber bundle locks center @ 8.5s (0.5s, -10dB)

**Continuity Requirements**:
- Layer colors: PE #1A1A2E, Copper #B87333, Steel #5A5A5A
- Fiber core/cladding ratio 1:12.5
- Same cable geometry as REF-001

## S03 — Mechanism: Light propagation and amplification
**Time**: 9.0-17.0s (8.0s)
**Narration**: "Light doesn't travel straight — it bounces. Total internal reflection traps it in a 9-micron core. Every 80 kilometers, an erbium-doped amplifier rebuilds the signal without converting to electricity."
**Opening Visual**: Extreme macro: Single fiber end-face. 1550nm laser pulse (visible blue proxy) enters core. Total internal reflection at core-cladding boundary.
**Main Action**: 1) Laser pulse enters core → TIR visualization. 2) Pulse travels 80km (time-compressed). 3) EDFA repeater cutaway: pump laser → erbium fiber → signal gain. 4) Amplified pulse exits.
**Closing Visual**: Amplified pulse exits repeater, continues down fiber. WDM channels hinted (subtle color shift).

**Camera**:
- Position: Extreme macro, dark field, ring light
- Movement: 1) Locked on fiber end (0-2s). 2) Rack focus to core center + slow dolly (2-4s). 3) Cut to repeater isometric (4-6s). 4) Dolly back to fiber exit (6-8s)
- Speed: Rack focus 1.5s, dolly 2s, cut, pull-back 1s
- Lens: Macro 100mm → isometric 35mm → macro 100mm
- Focus: Rack: cladding → core center → erbium fiber → output core
- Framing: Vertical 9:16, fiber centered. Repeater: cutaway fills frame.

**Reference Images**: REF-003, REF-004
**Flow Generation**: Image-to-Video (REF-003) + Image-to-Video (REF-004)
**Duration**: 8.0s
**Transition to Next**: WDM visualization: pulse splits into colored channels → map view

**Sound Cues**:
- SFX-004: Laser pulse 'ping' (subtle) @ 10.0s (0.2s, -8dB)
- SFX-005: EDFA pump laser hum + gain whoosh @ 13.0s (2.0s, -14dB)
- SFX-006: WDM channel separation chime @ 16.5s (0.5s, -10dB)

**Continuity Requirements**:
- Fiber core #E8E8F0, cladding #D0D0D0
- Laser pulse speed consistent (visual proxy for c/1.5)
- EDFA housing #3A3A3A, erbium fiber #E8E8FF glow
- Pulse never disperses or leaks into cladding

## S04 — Deep Dive: Wavelength Division Multiplexing — 80 lanes on one fiber
**Time**: 17.0-25.0s (8.0s)
**Narration**: "Here's the key: they don't send one signal. They send 80 simultaneously — each a slightly different infrared wavelength. One fiber becomes 80 lanes. That's how your 4K stream shares glass with a bank transfer and a billion other packets."
**Opening Visual**: Single fiber core. Laser pulse splits into 80 colored pulses (WDM channels). Each travels parallel without crossing.
**Main Action**: Spectral visualization: spectrum analyzer view → 80 peaks. Pulse train shows channel separation. Map overlay: global traffic routes.
**Closing Visual**: Global submarine cable map. Pulses travel routes. Landing station appears.

**Camera**:
- Position: Macro fiber → spectral view → global map (3-stage)
- Movement: 1) Locked macro (0-2s). 2) Pull back to spectral analyzer (2-4s). 3) Crane up to globe (4-8s).
- Speed: Slow crane, smooth transitions
- Lens: Macro 100mm → 50mm → 16mm (globe)
- Focus: Fiber → spectrum peaks → map routes
- Framing: Vertical 9:16, fiber centered → spectrum vertical → globe centered

**Reference Images**: REF-003, REF-005
**Flow Generation**: Image-to-Video (REF-003) + Text-to-Video (map animation)
**Duration**: 8.0s
**Transition to Next**: Crane down from globe to landing station (REF-005)

**Sound Cues**:
- SFX-007: 80-channel harmonic chord (subtle) @ 18.0s (3.0s, -20dB)
- SFX-008: Globe rotation whoosh @ 21.0s (2.0s, -15dB)

**Continuity Requirements**:
- WDM colors distinct but harmonious
- Cable routes match real map (Telegeography)
- Landing station matches REF-005

## S05 — Payoff: Connect engineering to viewer's experience
**Time**: 25.0-30.0s (5.0s)
**Narration**: "So the next time you click a link — remember: your request just rode a rainbow of laser light through glass at the bottom of the ocean. That's not magic. That's engineering. Subscribe for more."
**Opening Visual**: Landing station: Cable enters building, termination frame, strain relief. Technician connects patch cord.
**Main Action**: Patch cord connected → light pulses into local fiber → transition to user's device screen → video plays.
**Closing Visual**: User's phone screen shows this video. Pull back to globe: cable network pulses with light. Text: 'Engineered. Not magic.'

**Camera**:
- Position: Landing station medium → macro patch cord → device screen → globe pull-back
- Movement: 1) Tracking shot along cable tray. 2) Macro on connector. 3) Match cut to screen. 4) Globe crane pull-back.
- Speed: Tracking 1s, macro 0.5s, crane 2s
- Lens: 35mm → 100mm → 16mm
- Focus: Connector → screen text → globe network
- Framing: Vertical 9:16, vertical cable tray lines → screen centered → globe centered

**Reference Images**: REF-001, REF-005
**Flow Generation**: Image-to-Video (REF-001, REF-005) + Text-to-Video (device/globe)
**Duration**: 5.0s
**Transition to Next**: End — fade to black with channel logo

**Sound Cues**:
- SFX-009: Patch cord click + fiber link light @ 25.5s (0.5s, -6dB)
- SFX-010: Success chime @ 27.0s (0.5s, -8dB)
- BGM-001: Music swell and resolve @ 25.0s (5.0s, -20dB)

**Continuity Requirements**:
- Cable color matches REF-001
- Globe pulses use WDM colors from S04
- Final frame holds 1s for end screen
