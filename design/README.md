# KnowSynch Design System

This folder contains all UI/UX design references and mockups for the KnowSynch LMS platform.

## Folder Structure

```
design/
├── student/          # Student persona designs
│   └── dashboard.html
├── teacher/          # Teacher persona designs
├── parent/           # Parent/Guide persona designs
├── admin/            # Admin persona designs
└── common/           # Shared components & design tokens
```

## Design Philosophy

### Approach
- **Minimalist**: Apple-inspired clean design with generous white space
- **Subtle Colors**: Grayish-blue palette, professional and calming
- **Typography**: System fonts (-apple-system, SF Pro Display) with tight letter spacing
- **Consistency**: Standardized spacing (4px increments), border radius, and shadows

### Color Palette

#### Primary Colors (Muted & Professional)
- **Primary**: `#5B7C99` - Muted grayish-blue for primary actions
- **Primary Hover**: `#4A6580` - Darker shade for hover states
- **Primary Light**: `#E8EDF2` - Very light blue-gray for backgrounds

#### Status Colors
- **Success**: `#6B9080` - Muted sage green
- **Warning**: `#C4A35A` - Muted gold
- **Danger**: `#C97064` - Muted coral

#### Neutrals
- **Background Primary**: `#FFFFFF` - White
- **Background Secondary**: `#F7F8FA` - Very light cool gray
- **Background Tertiary**: `#FAFBFC` - Off-white
- **Text Primary**: `#1F2937` - Dark blue-gray
- **Text Secondary**: `#6B7280` - Medium gray
- **Text Tertiary**: `#9CA3AF` - Light gray
- **Border**: `#E5E7EB`

### Typography Scale
- **Heading 1**: 32px, weight 700, letter-spacing -1px
- **Heading 2**: 20px, weight 600, letter-spacing -0.3px
- **Heading 3**: 18px, weight 600, letter-spacing -0.3px
- **Body**: 14-15px, weight 400-500
- **Caption**: 12-13px, weight 500

### Spacing Scale
- **XS**: 4px
- **SM**: 8px
- **MD**: 12px
- **LG**: 16px
- **XL**: 20px
- **2XL**: 24px
- **3XL**: 32px

### Border Radius
- **SM**: 8px - Small elements (badges, chips)
- **MD**: 12px - Cards, inputs
- **LG**: 16px - Large cards
- **XL**: 20px - Hero sections

### Shadows
- **SM**: `0 1px 3px rgba(0, 0, 0, 0.03)` - Subtle elevation
- **MD**: `0 4px 12px rgba(0, 0, 0, 0.04)` - Cards
- **LG**: `0 8px 24px rgba(0, 0, 0, 0.06)` - Modals, popovers

## Usage

### Viewing Designs
Open any HTML file in your browser to view the design mockup:
```bash
open design/student/dashboard.html
```

### Converting to React
When implementing in React, reference these HTML files for:
1. **Layout structure** - Grid systems, spacing
2. **Color usage** - Where each color is applied
3. **Interactive states** - Hover, active, focus states
4. **Animations** - Timing functions and transitions

## Personas

### Student
**Focus**: Task completion, learning progress, subject performance
**Key Screens**:
- Dashboard (overview, today's tasks, subjects, streak)
- My Subjects
- Task List (pending/completed/missed)
- Flashcard Review
- Practice Tests
- Progress Analytics

### Teacher
**Focus**: Student management, content creation, performance monitoring
**Key Screens**:
- Dashboard (student overview, recent activity)
- My Subjects
- Create/Edit Notes (Markdown editor)
- Manage Students
- Unlock Notes
- Student Progress Reports

### Parent/Guide
**Focus**: Child monitoring, performance tracking, alerts
**Key Screens**:
- Dashboard (child's overview)
- Child Progress (by subject)
- Notifications (missed tasks, low scores)
- Weekly Reports

### Admin
**Focus**: System oversight, user management, analytics
**Key Screens**:
- Dashboard (system-wide metrics)
- Manage Teachers
- Manage Users
- School Years
- System Reports

## Design Principles

### 1. Clarity over Cleverness
- Use clear labels and intuitive layouts
- Avoid unnecessary decorative elements
- Prioritize readability and scannability

### 2. Consistency
- Reuse components across personas
- Maintain consistent spacing and sizing
- Use the same interaction patterns

### 3. Feedback
- Provide immediate visual feedback for all actions
- Use loading states for async operations
- Show success/error messages clearly

### 4. Accessibility
- Maintain WCAG AA contrast ratios (minimum 4.5:1)
- Use semantic HTML elements
- Ensure keyboard navigation works
- Include ARIA labels where needed

### 5. Performance
- Use subtle animations (0.2s-0.4s)
- Implement progressive loading
- Optimize images and assets

## Component Patterns

### Cards
- White background with subtle border
- 16px border radius
- 24px padding
- Subtle shadow on hover with slight lift

### Buttons
- Primary: Grayish-blue background, white text
- Secondary: White background, bordered
- Text: No background, colored text
- Padding: 10-12px vertical, 16-20px horizontal

### Form Inputs
- 12px border radius
- 1px border (--border)
- Focus: Primary color border
- Height: 44px minimum (touch-friendly)

### Navigation
- Active state: Primary color background
- Hover: Light background (--bg-tertiary)
- Icons: Minimal, geometric shapes

### Status Indicators
- Use colored backgrounds (10% opacity) with colored text
- Keep text short and scannable
- Position consistently (usually right side)

## Next Steps

1. Complete designs for all personas (teacher, parent, admin)
2. Create common component library
3. Document interaction patterns
4. Create responsive breakpoints reference
5. Build Figma design system (optional)

---

**Last Updated**: January 2026
**Design Lead**: Claude Code
**Version**: 1.0.0
