# Design Patterns (UI/UX)

## Common UI Patterns

### Navigation Patterns
- **Tab Navigation**: Horizontal tabs for section switching
- **Drawer Navigation**: Side menu sliding in
- **Stack Navigation**: iOS-style back navigation
- **Bottom Navigation**: Mobile app style (5 max items)

### Forms
- **Inline Validation**: Real-time feedback
- **Step-by-step Forms**: Break complex forms into steps
- **Progressive Disclosure**: Show fields as needed
- **Auto-save**: Save as user types

### Lists & Tables
- **Infinite Scroll**: Continuous loading
- **Pagination**: Page-based navigation
- **Virtual Scrolling**: For large lists (1000+ items)
- **Sortable & Filterable**: User control over data

### Feedback
- **Toast Messages**: Temporary, non-blocking
- **Modal Dialogs**: Important confirmations
- **In-page Alerts**: Persistent messages
- **Loading States**: Spinners, skeletons

### Empty States
- **Empty Result**: "No items found"
- **Error State**: "Something went wrong"
- **Loading State**: "Loading..."
- **Onboarding**: "Get started" states

## Design System Components

### Button Variants
- Primary: Main action (bold color)
- Secondary: Alternative action
- Tertiary: Subtle action (text only)
- Danger: Destructive action (red)

### Input Types
- Text Input: Single-line
- Textarea: Multi-line
- Select: Dropdown
- Radio: Single choice
- Checkbox: Multiple choices
- Date Picker: Calendar
- Autocomplete: Searchable list

### Typography
- H1: Page title (32px)
- H2: Section title (24px)
- H3: Subsection (20px)
- Body: Content (16px)
- Small: Helper text (12px)

## Accessibility (a11y)

### WCAG 2.1 AA Standards

- **Color Contrast**: 4.5:1 for normal text
- **Keyboard Navigation**: Tab through all controls
- **Focus Indicators**: Clear focus states
- **Alt Text**: Describe images
- **ARIA Labels**: Describe interactive elements

<!-- ✅ Good -->
<button aria-label="Close dialog">×</button>
<img src="logo.png" alt="Company Logo">
<label for="email">Email:</label>
<input id="email" type="email">

<!-- ❌ Bad -->
<button>×</button>
<img src="logo.png">
<input type="email">

Mobile Responsiveness
Breakpoints:

Mobile: 0-640px

Tablet: 640-1024px

Desktop: 1024px+

Touch Targets: Min 44x44px

Spacing: Adequate padding for mobile

Font Size: Min 16px (prevent zoom on iOS)

Common UI Mistakes
❌ Loading without spinner
❌ No empty states
❌ Buttons too small
❌ Forms without validation feedback
❌ No error handling
❌ Poor mobile experience
❌ Inaccessible color contrasts

