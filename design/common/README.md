# Common Design Components

## Overview
Shared design components and patterns used across all personas.

## Planned Components
- [ ] buttons.html - All button variants and states
- [ ] forms.html - Input fields, textareas, selects, checkboxes
- [ ] cards.html - Card variants and layouts
- [ ] modals.html - Modal dialogs and overlays
- [ ] navigation.html - Sidebar, top nav, breadcrumbs
- [ ] tables.html - Data tables with sorting, filtering
- [ ] charts.html - Progress bars, pie charts, line charts
- [ ] badges.html - Status badges, chips, tags
- [ ] tooltips.html - Tooltips and popovers
- [ ] notifications.html - Toast notifications, alerts
- [ ] loading.html - Skeleton screens, spinners
- [ ] empty-states.html - No data placeholders

## Design Tokens

### Colors
```css
--primary: #5B7C99;
--primary-hover: #4A6580;
--primary-light: #E8EDF2;
--success: #6B9080;
--warning: #C4A35A;
--danger: #C97064;

--bg-primary: #FFFFFF;
--bg-secondary: #F7F8FA;
--bg-tertiary: #FAFBFC;

--text-primary: #1F2937;
--text-secondary: #6B7280;
--text-tertiary: #9CA3AF;

--border: #E5E7EB;
--divider: #D1D5DB;
```

### Spacing
```css
--space-xs: 4px;
--space-sm: 8px;
--space-md: 12px;
--space-lg: 16px;
--space-xl: 20px;
--space-2xl: 24px;
--space-3xl: 32px;
```

### Border Radius
```css
--radius-sm: 8px;
--radius-md: 12px;
--radius-lg: 16px;
--radius-xl: 20px;
```

### Shadows
```css
--shadow-sm: 0 1px 3px rgba(0, 0, 0, 0.03);
--shadow-md: 0 4px 12px rgba(0, 0, 0, 0.04);
--shadow-lg: 0 8px 24px rgba(0, 0, 0, 0.06);
```

### Typography
```css
--font-family: -apple-system, BlinkMacSystemFont, 'SF Pro Display', 'Segoe UI', sans-serif;

--text-xs: 11px;
--text-sm: 12px;
--text-base: 14px;
--text-lg: 16px;
--text-xl: 18px;
--text-2xl: 20px;
--text-3xl: 24px;
--text-4xl: 32px;

--font-weight-normal: 400;
--font-weight-medium: 500;
--font-weight-semibold: 600;
--font-weight-bold: 700;
```

### Transitions
```css
--transition-fast: 0.2s cubic-bezier(0.4, 0, 0.2, 1);
--transition-base: 0.3s cubic-bezier(0.4, 0, 0.2, 1);
--transition-slow: 0.4s cubic-bezier(0.4, 0, 0.2, 1);
```

## Component Guidelines

### Buttons
- **Height**: 44px minimum (touch-friendly)
- **Padding**: 12px vertical, 20px horizontal
- **Border radius**: 10px
- **States**: Default, Hover (-2px translateY), Active (0px), Disabled (0.5 opacity)

### Cards
- **Background**: White
- **Border**: 1px solid var(--border)
- **Border radius**: 16px
- **Padding**: 24px
- **Hover**: Lift 2px with shadow-lg

### Form Inputs
- **Height**: 44px
- **Padding**: 12px
- **Border**: 1px solid var(--border)
- **Border radius**: 12px
- **Focus**: Primary color border, no outline

### Navigation Items
- **Padding**: 10px 12px
- **Border radius**: 8px
- **Active**: Primary background, white text
- **Hover**: Tertiary background

## Accessibility
- Minimum contrast ratio: 4.5:1 (WCAG AA)
- Focus indicators visible on all interactive elements
- Semantic HTML elements
- ARIA labels where needed
- Keyboard navigation support
