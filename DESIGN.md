# Design System — BISTLens

## Product Context
- **What this is:** Real-time Turkish stock market (BIST) analytics dashboard with technical indicators, trend analysis, and market overview
- **Who it's for:** Active traders, financial analysts, retail investors monitoring BIST stocks
- **Space/industry:** Financial technology / fintech dashboards
- **Project type:** Web app / analytics dashboard

## Aesthetic Direction
- **Direction:** Dark Modernist
- **Decoration level:** Intentional (subtle grid, minimal ornamentation, data-first)
- **Mood:** Professional, serious, data-dense. Like Bloomberg Terminal meets modern fintech. Dark background reduces eye strain during long trading sessions. Green/red price movements are the primary visual signal.
- **Why this works:** Financial users expect dark mode. It makes price action (green/red) instantly readable. Minimalist decoration keeps focus on data, not design.

## Typography
- **Display/Hero:** Geist (font-weight: 700) — clean, modern, highly readable at large sizes. Used for page titles and section headers.
- **Body:** DM Sans (font-weight: 400) — proven in financial dashboards, excellent readability at small sizes, neutral personality
- **UI/Labels:** DM Sans (font-weight: 500) — same as body, medium weight for buttons and labels
- **Data/Tables:** Geist Mono (tabular-nums) — monospace for price data, ensures numbers align vertically in tables
- **Code:** Geist Mono
- **Loading:** Google Fonts (Geist via Vercel, DM Sans via Google Fonts)
- **Scale:** 
  - xs: 12px
  - sm: 14px
  - base: 16px
  - lg: 18px
  - xl: 20px
  - 2xl: 24px
  - 3xl: 30px
  - 4xl: 36px

## Color
- **Approach:** Restrained with semantic accents (green/red for price action, blue for primary actions)
- **Primary:** #3B82F6 (blue) — CTAs, primary actions, "Refresh" button
- **Secondary:** #6B7280 (gray) — secondary actions, muted text
- **Neutrals:**
  - Background: #0A0B0D (near-black)
  - Surface: #111318 (slightly lighter for cards)
  - Border: #1F2937 (dark gray for dividers)
  - Text Primary: #F3F4F6 (off-white)
  - Text Muted: #9CA3AF (medium gray)
- **Semantic:**
  - Success/Bullish: #10B981 (green) — price up, bullish trend
  - Danger/Bearish: #EF4444 (red) — price down, bearish trend
  - Neutral: #6B7280 (gray) — neutral trend
  - Warning: #F59E0B (amber) — alerts, cautions
- **Dark mode:** Primary palette IS dark mode. Light mode not planned (financial users expect dark).

## Spacing
- **Base unit:** 4px
- **Density:** Comfortable (financial data needs breathing room, but not spacious)
- **Scale:**
  - 2xs: 2px (hairlines, minimal gaps)
  - xs: 4px (tight spacing)
  - sm: 8px (small gaps, button padding)
  - md: 16px (standard spacing, card padding)
  - lg: 24px (section spacing)
  - xl: 32px (major section breaks)
  - 2xl: 48px (page-level spacing)

## Layout
- **Approach:** Grid-disciplined (12-column grid, predictable alignment, data-first)
- **Grid:** 12 columns on desktop, 6 on tablet, 1 on mobile
- **Max content width:** 1400px
- **Border radius:** Minimal (4px on cards, 6px on buttons, no rounded corners on data tables)
- **Padding:** Cards use md (16px), page uses lg (24px)

## Motion
- **Approach:** Minimal-functional (only transitions that aid comprehension, no decorative animations)
- **Easing:** ease-out for enter, ease-in for exit, ease-in-out for state changes
- **Duration:** 150ms for micro interactions (hover states), 250ms for page transitions
- **No animations on:** data tables, price updates, real-time indicators (instant updates only)

## Component Patterns
- **Buttons:** Primary (blue bg, white text), Secondary (gray bg, white text), Ghost (transparent, gray text on hover)
- **Cards:** Dark surface (#111318) with 1px border (#1F2937), 16px padding, 4px border-radius
- **Tables:** Monospace font for numbers, left-aligned headers, right-aligned numbers, alternating row backgrounds (every other row slightly lighter)
- **Trend indicators:** Green up arrow (bullish), red down arrow (bearish), gray dash (neutral)
- **Price display:** Large, bold, monospace. Green if up, red if down, white if neutral.

## Decisions Log
| Date | Decision | Rationale |
|------|----------|-----------|
| 2026-05-27 | Dark Modernist aesthetic | Financial users work in dark mode; reduces eye strain; makes green/red price action pop |
| 2026-05-27 | DM Sans + Geist Mono typography | Proven in financial dashboards; highly readable at small sizes; neutral personality |
| 2026-05-27 | Restrained color approach | Green/red are the primary visual signals; blue for CTAs; everything else neutral |
| 2026-05-27 | Grid-disciplined layout | Data-first; predictable alignment; no creative asymmetry (traders need to scan quickly) |
| 2026-05-27 | Minimal motion | Financial data updates in real-time; animations would distract from price action |
