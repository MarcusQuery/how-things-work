topic: led lighting
mechanism_summary: Technical analysis of led lighting
key_components: []
operating_principles: []
claims:
- claim_id: c2947e3f
  claim_text: When forward-biased, electrons cross the p-n junction and recombine
    with holes, releasing energy as photons
  category: specification
  confidence: medium
  sources:
  - url: https://www.energy.gov/energysaver/led-lighting
    title: 'How LED Lights Work: The Physics of Light-Emitting Diodes'
    author: DOE
    publication: Energy.gov
    published_date: '2024-01-15T00:00:00'
    accessed_date: '2026-12-11T04:25:00'
    relevant_excerpt: LEDs produce light through electroluminescence in a semiconductor.
      When forward-biased, electrons cross the p-n junction and recombine with holes,
      releasing energy as photons. The color depends on the bandgap energy of the
      semiconductor material. Blue LEDs (InGaN) with yellow phosphor (YAG:Ce) create
      white light. Modern LEDs achieve 200+ lumens/watt with >50,000 hour lifetimes.
      The p-n junction is the heart - a boundary between p-type (hole-rich) and n-type
      (electron-rich) semiconductor.
    content_hash: led1
  notes: 'Extracted from How LED Lights Work: The Physics of Light-Emitting Diodes'
  verified: false
  created_at: '2026-12-11T16:25:34.370036'
  updated_at: '2026-12-11T16:25:34.370057'
- claim_id: f70fffd8
  claim_text: The color depends on the bandgap energy of the semiconductor material
  category: specification
  confidence: medium
  sources:
  - url: https://www.energy.gov/energysaver/led-lighting
    title: 'How LED Lights Work: The Physics of Light-Emitting Diodes'
    author: DOE
    publication: Energy.gov
    published_date: '2024-01-15T00:00:00'
    accessed_date: '2026-12-11T04:25:00'
    relevant_excerpt: LEDs produce light through electroluminescence in a semiconductor.
      When forward-biased, electrons cross the p-n junction and recombine with holes,
      releasing energy as photons. The color depends on the bandgap energy of the
      semiconductor material. Blue LEDs (InGaN) with yellow phosphor (YAG:Ce) create
      white light. Modern LEDs achieve 200+ lumens/watt with >50,000 hour lifetimes.
      The p-n junction is the heart - a boundary between p-type (hole-rich) and n-type
      (electron-rich) semiconductor.
    content_hash: led1
  notes: 'Extracted from How LED Lights Work: The Physics of Light-Emitting Diodes'
  verified: false
  created_at: '2026-12-11T16:25:34.370092'
  updated_at: '2026-12-11T16:25:34.370103'
- claim_id: 76d90300
  claim_text: The quantum-confined stark effect from piezoelectric fields reduces
    overlap
  category: physics_principle
  confidence: medium
  sources:
  - url: https://www.nrel.gov/solid-state-lighting/
    title: 'Semiconductor Physics of LEDs: Bandgaps, Quantum Wells, and Phosphor Conversion'
    author: NREL
    publication: National Renewable Energy Laboratory
    published_date: '2024-02-20T00:00:00'
    accessed_date: '2026-12-11T04:25:00'
    relevant_excerpt: Modern blue LEDs use InGaN/GaN multiple quantum wells (MQWs)
      as the active region. Electrons and holes are confined in 2-3nm thick wells,
      dramatically increasing recombination probability. The quantum-confined Stark
      effect from piezoelectric fields reduces overlap. Efficiency droop at high current
      remains a challenge - Auger recombination and carrier leakage are leading theories.
      Phosphor-converted white LEDs use YAG:Ce (yellow) or KSF (red) phosphors on
      blue chips. Remote phosphor designs improve color stability and thermal performance.
    content_hash: led2
  notes: 'Extracted from Semiconductor Physics of LEDs: Bandgaps, Quantum Wells, and
    Phosphor Conversion'
  verified: false
  created_at: '2026-12-11T16:25:34.370124'
  updated_at: '2026-12-11T16:25:34.370131'
- claim_id: 4f12219c
  claim_text: Efficiency droop at high current remains a challenge - auger recombination
    and carrier leakage are leading theories
  category: specification
  confidence: medium
  sources:
  - url: https://www.nrel.gov/solid-state-lighting/
    title: 'Semiconductor Physics of LEDs: Bandgaps, Quantum Wells, and Phosphor Conversion'
    author: NREL
    publication: National Renewable Energy Laboratory
    published_date: '2024-02-20T00:00:00'
    accessed_date: '2026-12-11T04:25:00'
    relevant_excerpt: Modern blue LEDs use InGaN/GaN multiple quantum wells (MQWs)
      as the active region. Electrons and holes are confined in 2-3nm thick wells,
      dramatically increasing recombination probability. The quantum-confined Stark
      effect from piezoelectric fields reduces overlap. Efficiency droop at high current
      remains a challenge - Auger recombination and carrier leakage are leading theories.
      Phosphor-converted white LEDs use YAG:Ce (yellow) or KSF (red) phosphors on
      blue chips. Remote phosphor designs improve color stability and thermal performance.
    content_hash: led2
  notes: 'Extracted from Semiconductor Physics of LEDs: Bandgaps, Quantum Wells, and
    Phosphor Conversion'
  verified: false
  created_at: '2026-12-11T16:25:34.370149'
  updated_at: '2026-12-11T16:25:34.370158'
- claim_id: f803b045
  claim_text: Leds require constant current, not constant voltage
  category: specification
  confidence: medium
  sources:
  - url: https://www.analog.com/en/technical-articles/led-driver-topologies.html
    title: 'LED Driver Electronics: Constant Current, PWM Dimming, and Power Factor
      Correction'
    author: Analog Devices
    publication: Analog Devices Technical Articles
    published_date: '2024-03-10T00:00:00'
    accessed_date: '2026-12-11T04:25:00'
    relevant_excerpt: 'LEDs require constant current, not constant voltage. Drivers
      use switching topologies: buck (step-down), boost (step-up), buck-boost, or
      flyback for isolation. High-power designs use flyback with primary-side regulation
      for cost. PWM dimming switches current at 1-20kHz - human eye averages brightness.
      Analog dimming reduces current but shifts color. Active PFC (power factor correction)
      shapes input current to match voltage, achieving >0.9 PF. Thermal foldback protects
      LEDs at high temperature. Flicker metrics (Pst LM, SVM) must meet IEEE 1789.'
    content_hash: led3
  notes: 'Extracted from LED Driver Electronics: Constant Current, PWM Dimming, and
    Power Factor Correction'
  verified: false
  created_at: '2026-12-11T16:25:34.370175'
  updated_at: '2026-12-11T16:25:34.370184'
- claim_id: 1886dce3
  claim_text: High-power designs use flyback with primary-side regulation for cost
  category: specification
  confidence: medium
  sources:
  - url: https://www.analog.com/en/technical-articles/led-driver-topologies.html
    title: 'LED Driver Electronics: Constant Current, PWM Dimming, and Power Factor
      Correction'
    author: Analog Devices
    publication: Analog Devices Technical Articles
    published_date: '2024-03-10T00:00:00'
    accessed_date: '2026-12-11T04:25:00'
    relevant_excerpt: 'LEDs require constant current, not constant voltage. Drivers
      use switching topologies: buck (step-down), boost (step-up), buck-boost, or
      flyback for isolation. High-power designs use flyback with primary-side regulation
      for cost. PWM dimming switches current at 1-20kHz - human eye averages brightness.
      Analog dimming reduces current but shifts color. Active PFC (power factor correction)
      shapes input current to match voltage, achieving >0.9 PF. Thermal foldback protects
      LEDs at high temperature. Flicker metrics (Pst LM, SVM) must meet IEEE 1789.'
    content_hash: led3
  notes: 'Extracted from LED Driver Electronics: Constant Current, PWM Dimming, and
    Power Factor Correction'
  verified: false
  created_at: '2026-12-11T16:25:34.370199'
  updated_at: '2026-12-11T16:25:34.370206'
- claim_id: 856512f9
  claim_text: Pwm dimming switches current at 1-20khz - human eye averages brightness
  category: specification
  confidence: medium
  sources:
  - url: https://www.analog.com/en/technical-articles/led-driver-topologies.html
    title: 'LED Driver Electronics: Constant Current, PWM Dimming, and Power Factor
      Correction'
    author: Analog Devices
    publication: Analog Devices Technical Articles
    published_date: '2024-03-10T00:00:00'
    accessed_date: '2026-12-11T04:25:00'
    relevant_excerpt: 'LEDs require constant current, not constant voltage. Drivers
      use switching topologies: buck (step-down), boost (step-up), buck-boost, or
      flyback for isolation. High-power designs use flyback with primary-side regulation
      for cost. PWM dimming switches current at 1-20kHz - human eye averages brightness.
      Analog dimming reduces current but shifts color. Active PFC (power factor correction)
      shapes input current to match voltage, achieving >0.9 PF. Thermal foldback protects
      LEDs at high temperature. Flicker metrics (Pst LM, SVM) must meet IEEE 1789.'
    content_hash: led3
  notes: 'Extracted from LED Driver Electronics: Constant Current, PWM Dimming, and
    Power Factor Correction'
  verified: false
  created_at: '2026-12-11T16:25:34.370214'
  updated_at: '2026-12-11T16:25:34.370218'
- claim_id: fa06d926
  claim_text: Analog dimming reduces current but shifts color
  category: specification
  confidence: medium
  sources:
  - url: https://www.analog.com/en/technical-articles/led-driver-topologies.html
    title: 'LED Driver Electronics: Constant Current, PWM Dimming, and Power Factor
      Correction'
    author: Analog Devices
    publication: Analog Devices Technical Articles
    published_date: '2024-03-10T00:00:00'
    accessed_date: '2026-12-11T04:25:00'
    relevant_excerpt: 'LEDs require constant current, not constant voltage. Drivers
      use switching topologies: buck (step-down), boost (step-up), buck-boost, or
      flyback for isolation. High-power designs use flyback with primary-side regulation
      for cost. PWM dimming switches current at 1-20kHz - human eye averages brightness.
      Analog dimming reduces current but shifts color. Active PFC (power factor correction)
      shapes input current to match voltage, achieving >0.9 PF. Thermal foldback protects
      LEDs at high temperature. Flicker metrics (Pst LM, SVM) must meet IEEE 1789.'
    content_hash: led3
  notes: 'Extracted from LED Driver Electronics: Constant Current, PWM Dimming, and
    Power Factor Correction'
  verified: false
  created_at: '2026-12-11T16:25:34.370226'
  updated_at: '2026-12-11T16:25:34.370231'
- claim_id: 1941052c
  claim_text: Active pfc (power factor correction) shapes input current to match voltage,
    achieving >0
  category: specification
  confidence: medium
  sources:
  - url: https://www.analog.com/en/technical-articles/led-driver-topologies.html
    title: 'LED Driver Electronics: Constant Current, PWM Dimming, and Power Factor
      Correction'
    author: Analog Devices
    publication: Analog Devices Technical Articles
    published_date: '2024-03-10T00:00:00'
    accessed_date: '2026-12-11T04:25:00'
    relevant_excerpt: 'LEDs require constant current, not constant voltage. Drivers
      use switching topologies: buck (step-down), boost (step-up), buck-boost, or
      flyback for isolation. High-power designs use flyback with primary-side regulation
      for cost. PWM dimming switches current at 1-20kHz - human eye averages brightness.
      Analog dimming reduces current but shifts color. Active PFC (power factor correction)
      shapes input current to match voltage, achieving >0.9 PF. Thermal foldback protects
      LEDs at high temperature. Flicker metrics (Pst LM, SVM) must meet IEEE 1789.'
    content_hash: led3
  notes: 'Extracted from LED Driver Electronics: Constant Current, PWM Dimming, and
    Power Factor Correction'
  verified: false
  created_at: '2026-12-11T16:25:34.370238'
  updated_at: '2026-12-11T16:25:34.370243'
- claim_id: '61594810'
  claim_text: Thermal foldback protects leds at high temperature
  category: specification
  confidence: medium
  sources:
  - url: https://www.analog.com/en/technical-articles/led-driver-topologies.html
    title: 'LED Driver Electronics: Constant Current, PWM Dimming, and Power Factor
      Correction'
    author: Analog Devices
    publication: Analog Devices Technical Articles
    published_date: '2024-03-10T00:00:00'
    accessed_date: '2026-12-11T04:25:00'
    relevant_excerpt: 'LEDs require constant current, not constant voltage. Drivers
      use switching topologies: buck (step-down), boost (step-up), buck-boost, or
      flyback for isolation. High-power designs use flyback with primary-side regulation
      for cost. PWM dimming switches current at 1-20kHz - human eye averages brightness.
      Analog dimming reduces current but shifts color. Active PFC (power factor correction)
      shapes input current to match voltage, achieving >0.9 PF. Thermal foldback protects
      LEDs at high temperature. Flicker metrics (Pst LM, SVM) must meet IEEE 1789.'
    content_hash: led3
  notes: 'Extracted from LED Driver Electronics: Constant Current, PWM Dimming, and
    Power Factor Correction'
  verified: false
  created_at: '2026-12-11T16:25:34.370261'
  updated_at: '2026-12-11T16:25:34.370267'
uncertainties: []
visual_metaphors_to_avoid:
- oversimplified analogies
- cartoon physics
- perpetual motion implications
diagrams_needed: []
sources:
- url: https://www.energy.gov/energysaver/led-lighting
  title: 'How LED Lights Work: The Physics of Light-Emitting Diodes'
  author: DOE
  publication: Energy.gov
  published_date: '2024-01-15T00:00:00'
  accessed_date: '2026-12-11T04:25:00'
  relevant_excerpt: LEDs produce light through electroluminescence in a semiconductor.
    When forward-biased, electrons cross the p-n junction and recombine with holes,
    releasing energy as photons. The color depends on the bandgap energy of the semiconductor
    material. Blue LEDs (InGaN) with yellow phosphor (YAG:Ce) create white light.
    Modern LEDs achieve 200+ lumens/watt with >50,000 hour lifetimes. The p-n junction
    is the heart - a boundary between p-type (hole-rich) and n-type (electron-rich)
    semiconductor.
  content_hash: led1
- url: https://www.nrel.gov/solid-state-lighting/
  title: 'Semiconductor Physics of LEDs: Bandgaps, Quantum Wells, and Phosphor Conversion'
  author: NREL
  publication: National Renewable Energy Laboratory
  published_date: '2024-02-20T00:00:00'
  accessed_date: '2026-12-11T04:25:00'
  relevant_excerpt: Modern blue LEDs use InGaN/GaN multiple quantum wells (MQWs) as
    the active region. Electrons and holes are confined in 2-3nm thick wells, dramatically
    increasing recombination probability. The quantum-confined Stark effect from piezoelectric
    fields reduces overlap. Efficiency droop at high current remains a challenge -
    Auger recombination and carrier leakage are leading theories. Phosphor-converted
    white LEDs use YAG:Ce (yellow) or KSF (red) phosphors on blue chips. Remote phosphor
    designs improve color stability and thermal performance.
  content_hash: led2
- url: https://www.analog.com/en/technical-articles/led-driver-topologies.html
  title: 'LED Driver Electronics: Constant Current, PWM Dimming, and Power Factor
    Correction'
  author: Analog Devices
  publication: Analog Devices Technical Articles
  published_date: '2024-03-10T00:00:00'
  accessed_date: '2026-12-11T04:25:00'
  relevant_excerpt: 'LEDs require constant current, not constant voltage. Drivers
    use switching topologies: buck (step-down), boost (step-up), buck-boost, or flyback
    for isolation. High-power designs use flyback with primary-side regulation for
    cost. PWM dimming switches current at 1-20kHz - human eye averages brightness.
    Analog dimming reduces current but shifts color. Active PFC (power factor correction)
    shapes input current to match voltage, achieving >0.9 PF. Thermal foldback protects
    LEDs at high temperature. Flicker metrics (Pst LM, SVM) must meet IEEE 1789.'
  content_hash: led3
generated_at: '2026-12-11T16:25:34.371312'
