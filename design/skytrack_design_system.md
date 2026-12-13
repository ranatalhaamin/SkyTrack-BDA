---
name: "SkyTrack — Design System"
description: "Calm, high-clarity analytics design system for US flight delay intelligence, inspired by Stripe, Linear, and Vercel."
---

## Overview

SkyTrack is a university Big Data Analytics dashboard for exploring 5.3 million US Bureau of Transportation Statistics (BTS) flights from January to September 2026. The interface is designed for instructors and students to inspect airline reliability, delay causes, temporal patterns, delay-risk predictions, and Pandas vs. Apache Spark benchmarks.

The visual language blends **Minimalism** and **Corporate / Modern** precision: generous whitespace, crisp 1px borders, soft ambient elevation, and restrained aviation cues (a minimal runway/paper-plane emblem, clean tabular numbers, and purposeful status hues).

## Colors

The palette anchors on **Deep Navy** (`#0B2545`) for primary authority and **Sky Blue** (`#2F80ED`) for interactive focus and active navigation, supported by semantic data hues: **Delay Orange** (`#F2994A`), **Cancel Red** (`#EB5757`), and **On-Time Green** (`#27AE60`). Light mode is the default (`#F6F8FB` canvas with `#FFFFFF` cards), paired with a deliberate deep-navy dark mode (`#031427` canvas with `#0B1C30` cards).

- **Brand & Data Hues:** Preserved verbatim across modes for consistent chart legends, status indicators, and aviation data encoding.
- **Mode-Specific Surfaces & Text:** Adapted between light and dark themes to maintain >= 4.5:1 WCAG AA contrast on all text and interactive controls.

```yaml
colors:
  navy-primary: "#0B2545"
  sky-accent: "#2F80ED"
  delay-orange: "#F2994A"
  cancel-red: "#EB5757"
  ontime-green: "#27AE60"
  light:
    primary: "#0B2545"
    on-primary: "#FFFFFF"
    primary-container: "#EBF1FF"
    on-primary-container: "#0B2545"
    secondary: "#005CBA"
    on-secondary: "#FFFFFF"
    secondary-container: "#ECF0FF"
    on-secondary-container: "#002F65"
    tertiary: "#904D00"
    on-tertiary: "#FFFFFF"
    tertiary-container: "#FFEDE3"
    on-tertiary-container: "#4D2600"
    error: "#B02C31"
    on-error: "#FFFFFF"
    error-container: "#FFEDEB"
    on-error-container: "#8E101C"
    ontime: "#006D37"
    on-ontime: "#FFFFFF"
    ontime-container: "#E6F7ED"
    on-ontime-container: "#00391A"
    background: "#F6F8FB"
    on-background: "#0B1C30"
    surface: "#F6F8FB"
    surface-container-lowest: "#FFFFFF"
    surface-container-low: "#EFF4FF"
    surface-container: "#E5EEFF"
    surface-container-high: "#DCE9FF"
    on-surface: "#0B1C30"
    on-surface-variant: "#505F76"
    outline: "#74777F"
    outline-variant: "#E2E8F0"
    inverse-surface: "#213145"
    inverse-on-surface: "#EAF1FF"
  dark:
    primary: "#B1C7F0"
    on-primary: "#0B2545"
    primary-container: "#193151"
    on-primary-container: "#D5E3FF"
    secondary: "#7CABFF"
    on-secondary: "#002F65"
    secondary-container: "#00458E"
    on-secondary-container: "#ECF0FF"
    tertiary: "#FFB77D"
    on-tertiary: "#4D2600"
    tertiary-container: "#4D2600"
    on-tertiary-container: "#FFDCC3"
    error: "#FFB3AF"
    on-error: "#68000E"
    error-container: "#8E101C"
    on-error-container: "#FFDAD7"
    ontime: "#61DE8A"
    on-ontime: "#00391A"
    ontime-container: "#005228"
    on-ontime-container: "#C3FFCE"
    background: "#031427"
    on-background: "#E6EEF8"
    surface: "#031427"
    surface-container-lowest: "#0B1C30"
    surface-container-low: "#102034"
    surface-container: "#1B2B3F"
    surface-container-high: "#26364A"
    on-surface: "#E6EEF8"
    on-surface-variant: "#9CACC5"
    outline: "#8E9098"
    outline-variant: "#213145"
    inverse-surface: "#D3E4FE"
    inverse-on-surface: "#213145"
```

## Typography

**Inter** serves as both the headline and body font family, delivering crisp geometric legibility for large tabular KPI figures (`tabular-nums`) and dense analytical tables. **Red Hat Mono** supports airport codes, route identifiers, and benchmark execution timings.

```yaml
typography:
  display-lg:
    fontFamily: "Inter"
    fontSize: 36px
    fontWeight: 700
    lineHeight: 44px
    letterSpacing: -0.75px
  display-lg-mobile:
    fontFamily: "Inter"
    fontSize: 28px
    fontWeight: 700
    lineHeight: 34px
    letterSpacing: -0.5px
  headline-lg:
    fontFamily: "Inter"
    fontSize: 28px
    fontWeight: 700
    lineHeight: 34px
    letterSpacing: -0.5px
  headline-md:
    fontFamily: "Inter"
    fontSize: 22px
    fontWeight: 600
    lineHeight: 28px
    letterSpacing: -0.25px
  title-md:
    fontFamily: "Inter"
    fontSize: 16px
    fontWeight: 600
    lineHeight: 24px
    letterSpacing: 0px
  title-sm:
    fontFamily: "Inter"
    fontSize: 14px
    fontWeight: 600
    lineHeight: 20px
    letterSpacing: 0px
  body-md:
    fontFamily: "Inter"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 20px
    letterSpacing: 0px
  body-sm:
    fontFamily: "Inter"
    fontSize: 13px
    fontWeight: 400
    lineHeight: 18px
    letterSpacing: 0px
  label-lg:
    fontFamily: "Inter"
    fontSize: 13px
    fontWeight: 500
    lineHeight: 18px
    letterSpacing: 0px
  label-sm:
    fontFamily: "Inter"
    fontSize: 12px
    fontWeight: 500
    lineHeight: 16px
    letterSpacing: 0px
  mono-sm:
    fontFamily: "Red Hat Mono"
    fontSize: 12px
    fontWeight: 500
    lineHeight: 16px
    letterSpacing: 0px
```

## Layout & Spacing

Desktop layouts target **1440px** width and adapt cleanly down to tablet viewports (`768px`–`1024px`). A fixed **240px** left sidebar anchors navigation on desktop (collapsing behind a toggle on smaller viewports), paired with a top header bar and a **12-column fluid grid** (`24px` gutters and `24px` page margins) on an `8px` spacing rhythm.

```yaml
spacing:
  gutter-xs: 4px
  gutter-sm: 8px
  gutter-md: 16px
  gutter-lg: 24px
  gutter-xl: 32px
  section: 48px
  page-margin: 24px
```

## Elevation & Depth

Cards sit on `#FFFFFF` (`light-surface-container-lowest`) over the `#F6F8FB` (`light-surface`) canvas, separated by a crisp **1px light border** (`light-outline-variant`) and a subtle ambient shadow (`0 1px 2px rgba(11, 37, 69, 0.04)`). Dark mode replaces shadows with tonal surface stepping (`#031427` → `#0B1C30` → `#102034`) and subtle `1px` slate borders (`#213145`).

## Shapes

All dashboard cards, chart containers, and form panels use **12px** (`rounded-md`) corners. Interactive inputs, buttons, and table wrappers use **8px** (`rounded`), while small badges and filter chips use **4px** (`rounded-sm`) or pill (`rounded-full`) geometry.

```yaml
rounded:
  sm: 4px
  DEFAULT: 8px
  md: 12px
  lg: 16px
  full: 9999px
```

## Motion & Micro-interaction

Transitions are crisp and understated: hover states, theme toggles, and chip selections resolve in `150ms`, while panel updates and prediction gauge sweeps settle in `220ms` with a decelerating curve. Nothing loops or animates purely for decoration, and `prefers-reduced-motion` is respected.

```yaml
motion:
  state-change:
    duration: 150ms
    delay: 0ms
    timingFunction: ease-out
  surface-enter:
    duration: 220ms
    delay: 0ms
    timingFunction: cubic-bezier(0.2, 0, 0, 1)
```

## Voice & Content Strategy

- **Tone of voice:** Analytical, concise, and academic without jargon. State findings plainly (e.g., "July is the worst month, with a 28% delay rate") and avoid marketing fluff.
- **Capitalisation:** Sentence case for page subtitles, insights, table headers, and form labels; Title Case for navigation items and proper nouns (e.g., "US BTS On-Time Performance").
- **Numbers & units:** Always apply `tabular-nums`. Format flight counts with commas (`5,298,998`), percentages to two decimals on KPIs (`23.48%`) and one decimal on chart labels (`35.2%`), and durations in minutes (`9.22 min`).
- **Do's and Don'ts:**
  - **Do** keep the 240px left sidebar, top bar, card borders, and typography identical across all 8 screens.
  - **Do** use minimal chart gridlines, direct labels, and consistent status hues (`#27AE60` on-time, `#F2994A` delayed, `#EB5757` cancelled, `#2F80ED` accent).
  - **Don't** use stock photos, cartoon planes, or decorative gradients.

## Components

Component implementations live as individual HTML sticker sheet files in
`components/`. Each file contains the canonical, styled HTML components with
`<!-- COMPONENT: name -->` comment markers. Read each file before use.

- **Badge** → `@components/badge.html` — `badge-numeric`, `badge-dot`
- **Button** → `@components/button.html` — `button-primary`, `button-icon`, `button-with-icon`
- **Card** → `@components/card.html` — `card-elevated`, `card-action`, `card-interactive`, `card-interactive-2`
- **Chip** → `@components/chip.html` — `chip-action`, `chip-input`, `chip-with-icon`
- **Input Field** → `@components/input-field.html` — `input-field-text`, `input-field-icon`
- **Select** → `@components/select.html` — `select-native`, `select-custom`
- **Slider** → `@components/slider.html` — `slider-continuous`, `slider-discrete`, `slider-range`
- **Table** → `@components/table.html` — `table-standard`, `table-interactive`, `table-selectable`
- **Typography** → `@components/typography.html` — `typography-display`, `typography-body`, `typography-label`
