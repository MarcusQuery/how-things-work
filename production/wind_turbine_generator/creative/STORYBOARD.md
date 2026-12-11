# STORYBOARD.md — wind turbine generator

**Slug**: wind_turbine_generator
**Total Duration**: 30.0s
**Scene Count**: 5
**Generated**: 2026-12-11T16:31:16.086265

## S01 — Hook: Contrast visible simplicity with hidden complexity
**Time**: 0.0-4.0s (4.0s)
**Narration**: "These blades look like they just spin. But inside that nacelle? A gearbox turning 15 RPM into 1500, and a generator where magnets dance past copper at precisely the right speed."
**Opening Visual**: Low angle: Three 60m blades rotating at 15 RPM. Golden hour light. Camera pushes in toward nacelle.
**Main Action**: Continuous dolly from blades → nacelle skin → cut into interior.
**Closing Visual**: Nacelle cutaway revealed: rotor → main shaft → gearbox → generator.

**Camera**:
- Position: Low angle, 35mm, 50m from turbine
- Movement: Dolly forward 40m over 4s, slight crane up
- Speed: Steady 10m/s virtual
- Lens: 35mm → 24mm
- Focus: Blade tips → nacelle center
- Framing: Vertical 9:16, blades upper 2/3 → nacelle centered

**Reference Images**: REF-001
**Flow Generation**: Image-to-Video (REF-001)
**Duration**: 4.0s
**Transition to Next**: Match cut: nacelle exterior → nacelle cutaway interior

**Sound Cues**:
- SFX-001: Wind through blades + distant turbine hum @ 0.0s (4.0s, -15dB)
- BGM-001: Subtle ambient drone @ 0.0s (30.0s, -28dB)

**Continuity Requirements**:
- Blade color #E0E0E0, tower #4A4A4A
- Rotation 15 RPM (1 rev per 4s)
- Golden hour lighting consistent

## S02 — Discovery: Drivetrain architecture revealed
**Time**: 4.0-9.0s (5.0s)
**Narration**: "Three stages. The rotor captures wind at 15 RPM. The gearbox multiplies it 100x. The generator converts rotation to electricity via Faraday's law — spinning magnets, stationary copper, induced current."
**Opening Visual**: Exploded isometric: Rotor → main shaft → 3-stage planetary gearbox → generator rotor/stator.
**Main Action**: Components assemble: rotor locks to shaft → shaft engages gearbox sun gear → planet carrier spins → generator rotor locks.
**Closing Visual**: Assembled drivetrain, arrows showing 15 RPM → 1500 RPM → electrical frequency.

**Camera**:
- Position: Isometric, 30° elevation, 45° azimuth
- Movement: Slow orbit 15° over 5s, components animate in
- Speed: Orbit 3°/s
- Lens: 50mm equiv, orthographic preferred
- Focus: Deep, all components sharp
- Framing: Vertical 9:16, drivetrain centered, rotation arrows overlay

**Reference Images**: REF-002
**Flow Generation**: Image-to-Video (REF-002) + Text-to-Video (assembly animation)
**Duration**: 5.0s
**Transition to Next**: Zoom into generator air gap (REF-002 → REF-003)

**Sound Cues**:
- SFX-002: Gear meshing whine (rising pitch) @ 4.5s (3.0s, -14dB)
- SFX-003: Generator electrical hum begins @ 8.0s (2.0s, -12dB)

**Continuity Requirements**:
- Gear ratio visually 1:100 (small → large)
- Rotor/stator proportions consistent
- Shaft alignment perfect

## S03 — Mechanism: Electromagnetic induction in action
**Time**: 9.0-17.0s (8.0s)
**Narration**: "As the rotor spins, its magnetic field sweeps past copper coils. That changing flux pushes electrons back and forth — 50 or 60 times per second. That's AC power, born from motion and magnetism."
**Opening Visual**: Extreme close-up: Rotor magnets (NdFeB, #1A1A1A) passing stator teeth. Magnetic field lines visualized (animated).
**Main Action**: 1) Rotor magnet approaches stator tooth → flux builds. 2) Flux peaks → current peak. 3) Magnet passes → flux collapses → current reverses. 4) Sine wave visualization synchronized.
**Closing Visual**: Three-phase visualization: 3 sine waves 120° apart. Frequency counter: 60 Hz.

**Camera**:
- Position: Macro, perpendicular to air gap, 5cm
- Movement: 1) Locked (0-3s). 2) Rack focus magnet→coil (3-4s). 3) Slow orbit 10° (4-8s).
- Speed: Orbit 2.5°/s
- Lens: Macro 100mm
- Focus: Rack: magnet surface → coil winding → field lines
- Framing: Vertical 9:16, air gap centered, sine wave overlay bottom

**Reference Images**: REF-003
**Flow Generation**: Image-to-Video (REF-003) + Text-to-Video (field lines + sine wave)
**Duration**: 8.0s
**Transition to Next**: Pull back from generator → power converter cabinet (REF-004)

**Sound Cues**:
- SFX-004: 60Hz electrical hum (pure tone) @ 9.0s (8.0s, -10dB)
- SFX-005: Phase shift click (3-phase) @ 12.0s (0.3s, -15dB)

**Continuity Requirements**:
- Magnet #1A1A1A, copper #B87333, steel #707070
- 60Hz = 16.67ms period, 3 phases 5.56ms apart
- Field line style consistent

## S04 — Deep Dive: Power electronics tame the wild wind
**Time**: 17.0-25.0s (8.0s)
**Narration**: "But turbine speed varies with wind. So the wild AC gets rectified to DC, then inverted back to perfect 60Hz AC — phase-locked to the grid. That's the secret: power electronics tame the wind into utility-grade electricity."
**Opening Visual**: Power converter cabinet cutaway: Rectifier → DC link (capacitors) → Inverter (IGBTs) → Filter → Grid.
**Main Action**: Signal flow animation: Wild AC (variable freq) → Rectifier → Smooth DC → Inverter (PWM) → Clean 60Hz sine → Grid sync.
**Closing Visual**: Grid synchronization scope: Inverter output locks to grid phase. Green checkmark.

**Camera**:
- Position: Cutaway cabinet, isometric 30°
- Movement: Slow orbit 20°, signal flow arrows animate
- Speed: Orbit 2.5°/s
- Lens: 35mm equiv, slight perspective
- Focus: Component sequence: rectifier → DC link → inverter
- Framing: Vertical 9:16, cabinet fills frame, signal overlay

**Reference Images**: REF-004
**Flow Generation**: Image-to-Video (REF-004) + Text-to-Video (signal flow)
**Duration**: 8.0s
**Transition to Next**: Pull back from cabinet → transmission lines → landscape (REF-001, REF-005)

**Sound Cues**:
- SFX-006: Rectifier diode switching (subtle) @ 17.5s (1.0s, -18dB)
- SFX-007: Inverter PWM whistle (high freq) @ 20.0s (2.0s, -20dB)
- SFX-008: Grid sync 'lock' tone @ 24.0s (0.5s, -8dB)

**Continuity Requirements**:
- IGBT modules visible in inverter
- DC link capacitors #3A3A3A
- Grid sync visualization consistent style

## S05 — Payoff: Connect to viewer's light switch
**Time**: 25.0-30.0s (5.0s)
**Narration**: "Next time you flip a switch — some of those electrons were pushed by wind across a magnetic field, tamed by power electronics, and delivered through the grid. That's not luck. That's engineering. Subscribe for more."
**Opening Visual**: Transmission lines from wind farm → substation → distribution → neighborhood transformer → home service drop.
**Main Action**: Camera follows lines → transformer → service panel → light switch. Finger flips switch. Bulb illuminates.
**Closing Visual**: Bulb glow → pull back to wind farm at sunset. Text: 'Engineered. Not luck.'

**Camera**:
- Position: Tracking along lines → macro switch → pull back to landscape
- Movement: 1) Tracking along lines (0-2s). 2) Macro on switch (2-3s). 3) Crane pull-back to wide (3-5s).
- Speed: Tracking 1s, macro 0.5s, crane 2s
- Lens: 35mm → 100mm → 16mm
- Focus: Lines → switch mechanism → turbine array
- Framing: Vertical 9:16, lines vertical → switch centered → turbines centered

**Reference Images**: REF-001, REF-005
**Flow Generation**: Image-to-Video (REF-001, REF-005) + Text-to-Video (switch/bulb)
**Duration**: 5.0s
**Transition to Next**: End — fade to black with channel logo

**Sound Cues**:
- SFX-009: Switch click + bulb warm-up @ 25.5s (0.5s, -6dB)
- SFX-010: Success resolve chord @ 27.0s (0.5s, -8dB)
- BGM-001: Music resolve @ 25.0s (5.0s, -20dB)

**Continuity Requirements**:
- Turbine array matches REF-001
- Sunset lighting consistent
- Final frame holds for end screen
