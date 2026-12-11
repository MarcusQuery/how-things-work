# STORYBOARD.md — led lighting

**Slug**: led_lighting
**Total Duration**: 30.0s
**Scene Count**: 5
**Generated**: 2026-12-11T16:25:34.393423

## S01 — Hook: Reveal the quantum magic inside every light bulb
**Time**: 0.0-4.0s (4.0s)
**Narration**: "Right now, trillions of electrons are falling across a quantum cliff inside this bulb — and each fall emits a single photon of light."
**Opening Visual**: Macro shot: LED die surface. Electrons (blue) and holes (red) flow toward the active region. Camera pushes through phosphor layer → quantum wells.
**Main Action**: Electrons and holes accelerate toward InGaN quantum wells. Recombination flashes — photons born at the quantum level.
**Closing Visual**: Photons escape the die, hit yellow phosphor, emerge as white light. Pull back to reveal full LED package.

**Camera**:
- Position: Extreme macro, 100mm, 1mm from die surface
- Movement: Smooth push through layers: phosphor → encapsulant → quantum wells
- Speed: Steady 0.25mm/s virtual
- Lens: Macro 100mm → 50mm transition
- Focus: Rack: phosphor surface → quantum well plane
- Framing: Vertical 9:16, quantum well centered, phosphor above

**Reference Images**: REF-001
**Flow Generation**: Image-to-Video (REF-001)
**Duration**: 4.0s
**Transition to Next**: Match cut: photon leaving die → cross-section of LED package

**Sound Cues**:
- SFX-001: Quantum 'pop' of photon emission (subtle) @ 0.5s (0.1s, -12dB)
- BGM-001: Subtle crystalline ambient drone @ 0.0s (30.0s, -28dB)

**Continuity Requirements**:
- Photon color #00D4FF (blue) consistent
- Phosphor #FFD700 (YAG:Ce yellow)
- Quantum well layers 2-3nm thick visually distinct

## S02 — Discovery: The semiconductor sandwich that makes light
**Time**: 4.0-9.0s (5.0s)
**Narration**: "But it's not magic. It's a precision sandwich: n-type electrons, p-type holes, and between them — quantum wells thinner than a virus where light is born."
**Opening Visual**: Orthographic cross-section of LED die. Layers peel: sapphire substrate → n-GaN → InGaN/GaN MQWs (5 wells) → p-GaN → metal contact.
**Main Action**: Animated layer separation: each layer lifts to reveal quantum wells. Electrons flow down, holes flow up. They meet in the wells.
**Closing Visual**: Quantum wells centered. Labels: '2-3nm InGaN wells', 'GaN barriers', 'Electron-hole recombination here'.

**Camera**:
- Position: Orthographic side view, 5mm from die edge
- Movement: Static (subject animates: layer peel + carrier flow)
- Speed: Layer peel 1.5s, carrier animation loops
- Lens: Orthographic / 50mm equivalent
- Focus: Deep, all layers sharp
- Framing: Vertical 9:16, cross-section 80% height, centered

**Reference Images**: REF-002
**Flow Generation**: Image-to-Video (REF-002) + Text-to-Video (carrier animation)
**Duration**: 5.0s
**Transition to Next**: Macro zoom into single quantum well (REF-002 → REF-003)

**Sound Cues**:
- SFX-002: Layer separation 'click' @ 4.5s (0.2s, -10dB)
- SFX-003: Carrier flow whoosh (electrons + holes) @ 5.5s (3.0s, -15dB)

**Continuity Requirements**:
- Layer colors: n-GaN #2D3A4A, MQWs #00D4FF, p-GaN #4A4A4A
- 5 quantum wells visible, 2-3nm each
- Carrier flow direction consistent (electrons down, holes up)

## S03 — Mechanism: Quantum confinement and photon birth
**Time**: 9.0-17.0s (8.0s)
**Narration**: "Inside each 3-nanometer well, quantum mechanics traps electrons and holes. Their wavefunctions overlap. When they recombine — bang — a blue photon is born. Billions of times per second."
**Opening Visual**: Extreme macro: Single InGaN quantum well (3nm). Electron wavefunction (blue cloud) and hole wavefunction (red cloud) overlap. Recombination event: photon emitted.
**Main Action**: 1) Wavefunction overlap visualization. 2) Recombination event: photon emitted at bandgap energy (2.7eV → 450nm blue). 3) Photon escapes well, travels through p-GaN. 4) Multiple quantum wells firing in sequence (staggered timing).
**Closing Visual**: Array of 5 quantum wells firing. Photons funnel toward surface. Label: '5 MQWs × 10¹⁹ recombinations/sec'.

**Camera**:
- Position: Extreme macro, dark field, perpendicular to well plane
- Movement: 1) Locked on well (0-2s). 2) Rack focus to wavefunction overlap (2-4s). 3) Slow orbit 15° (4-6s). 4) Pull back to show all 5 wells (6-8s).
- Speed: Orbit 3.75°/s, pull-back 1.5mm/s
- Lens: Macro 200mm (1:0.5)
- Focus: Rack: barrier → well center → adjacent well
- Framing: Vertical 9:16, well horizontal center, photon trajectory diagonal

**Reference Images**: REF-003
**Flow Generation**: Image-to-Video (REF-003)
**Duration**: 8.0s
**Transition to Next**: Photon exits die → phosphor layer macro (REF-004)

**Sound Cues**:
- SFX-004: Photon emission chime (450nm pitch) @ 10.0s (0.1s, -8dB)
- SFX-005: MQW cascade rhythm (5 beats) @ 13.0s (2.0s, -12dB)
- SFX-006: Photon escape whoosh @ 16.0s (0.5s, -10dB)

**Continuity Requirements**:
- InGaN well #00D4FF, GaN barrier #2D3A4A
- Photon wavelength 450nm visualized as #00D4FF
- 5 wells visible, staggered firing
- No photon leakage into barriers

## S04 — Deep Dive: Phosphor conversion — blue becomes white
**Time**: 17.0-25.0s (8.0s)
**Narration**: "But blue alone isn't white. The secret: a yellow phosphor blanket. Blue photons hit cerium-doped yttrium aluminum garnet — each collision spawns a yellow photon. Blue + yellow = white. Tuning the mix gives warm 2700K or cool 6500K."
**Opening Visual**: Macro: Blue photons (450nm) rain down on YAG:Ce phosphor layer. Each impact: blue in → yellow out (550-580nm). Stokes shift visualized.
**Main Action**: 1) Blue photon absorption → Ce³⁺ excitation. 2) Yellow photon emission (550-580nm). 3) Unabsorbed blue + converted yellow mix. 4) CCT slider: 2700K (more phosphor) → 6500K (less phosphor). 4) CRI visualization: R9 red fidelity.
**Closing Visual**: Phosphor layer glowing uniform white. Spectral power distribution overlay: blue peak + broad yellow hump. CRI 90+ badge.

**Camera**:
- Position: Macro 50mm, angled 30° to phosphor surface
- Movement: 1) Locked (0-2s). 2) Slow pull back + rotate 20° (2-5s). 3) Rack focus: phosphor particles → spectral graph (5-8s).
- Speed: Pull back 1mm/s, rotation 6.6°/s
- Lens: Macro 50mm → 35mm (graph)
- Focus: Rack: phosphor surface → spectral distribution
- Framing: Vertical 9:16, phosphor left, graph right split

**Reference Images**: REF-004
**Flow Generation**: Image-to-Video (REF-004) + Text-to-Video (spectral animation)
**Duration**: 8.0s
**Transition to Next**: Photon stream exits package → bulb → room (REF-001, REF-005)

**Sound Cues**:
- SFX-007: Phosphor conversion 'shimmer' @ 18.0s (3.0s, -14dB)
- SFX-008: CCT slider 'tick' (2700K→6500K) @ 22.0s (0.2s, -10dB)

**Continuity Requirements**:
- YAG:Ce phosphor #FFD700, particle size 10-20µm visible
- Blue photon #00D4FF, yellow photon #FFD700
- Spectral graph: 450nm peak + 550-580nm broad hump

## S05 — Payoff: From quantum cliff to your bedside lamp
**Time**: 25.0-30.0s (5.0s)
**Narration**: "Next time you flip a switch — remember: you just sent electrons tumbling down a quantum cliff, through five atom-thin traps, past a phosphor cloud, to light your room. That's not a bulb. That's quantum engineering. Subscribe for more."
**Opening Visual**: LED package → driver circuit (flyback) → AC mains. Light exits package, fills room. Cut to: finger on switch.
**Main Action**: 1) Driver circuit animation: AC → PFC → flyback → constant current. 2) LED lights up. 3) Room fills with light. 4) Pull back: bedside lamp at 3AM. 5) Text: 'Quantum engineering. Not magic.'
**Closing Visual**: Bedside lamp glow. Pull back through window → city lights → starry sky. 'Every photon has a quantum origin.'

**Camera**:
- Position: Sequence: Driver macro → LED package → room wide → window pull-back
- Movement: 1) Macro driver (0-1s). 2) Cut to package (1-2s). 3) Room wide (2-3s). 4) Crane pull-back through window (3-5s).
- Speed: Crane pull-back 3m/s virtual
- Lens: 100mm → 35mm → 16mm
- Focus: Driver → package → room → stars
- Framing: Vertical 9:16, vertical lines dominate (wires, lamp, window)

**Reference Images**: REF-001, REF-005
**Flow Generation**: Image-to-Video (REF-001, REF-005) + Text-to-Video (driver animation)
**Duration**: 5.0s
**Transition to Next**: End — fade to black with channel logo

**Sound Cues**:
- SFX-009: Driver startup 'hum' (PFC + switching) @ 25.2s (0.5s, -12dB)
- SFX-010: LED turn-on 'bloom' @ 26.0s (0.3s, -8dB)
- BGM-001: Music resolve to major chord @ 25.0s (5.0s, -20dB)

**Continuity Requirements**:
- LED package matches REF-001
- Driver topology: flyback with primary-side regulation visible
- Final frame holds for end screen
