# Design Document

## Overview

This design document outlines the implementation approach for migrating the Velmore Arts customer-facing pages from custom CSS to Tailwind CSS. The migration will be performed incrementally, starting with the Tailwind configuration, then the base template (navbar, footer, chatbot), followed by individual page templates. The existing visual design will be preserved while gaining the benefits of Tailwind's utility-first approach.

## Architecture

### Build Pipeline

```
┌─────────────────┐     ┌──────────────────┐     ┌─────────────────┐
│  input.css      │────▶│  Tailwind CLI    │────▶│  tailwind.css   │
│  (directives)   │     │  (build process) │     │  (compiled)     │
└─────────────────┘     └──────────────────┘     └─────────────────┘
                               │
                               ▼
                        ┌──────────────────┐
                        │ tailwind.config  │
                        │ (brand colors,   │
                        │  content paths)  │
                        └──────────────────┘
```

### Template Hierarchy

```
base.html (Tailwind)
├── Navbar Component
├── Chatbot Widget Component
├── Footer Component
│
├── homepage.html (extends base)
├── products.html (extends base)
├── about.html (extends base)
└── contact.html (extends base)
```

## Components and Interfaces

### 1. Tailwind Configuration

The `tailwind.config.js` will be extended with Velmore brand colors and custom configurations:

```javascript
module.exports = {
  content: [
    './chat/templates/**/*.html',
    './static/js/**/*.js',
  ],
  theme: {
    extend: {
      colors: {
        'velmore-gold': '#F5B800',
        'velmore-gold-dark': '#C69320',
        'velmore-dark': '#1a1a1a',
      },
      fontFamily: {
        'sans': ['Segoe UI', 'Tahoma', 'Geneva', 'Verdana', 'sans-serif'],
      },
    },
  },
  plugins: [],
}
```

### 2. CSS Input File

The `static/css/input.css` will contain Tailwind directives and any custom utilities:

```css
@tailwind base;
@tailwind components;
@tailwind utilities;

@layer components {
  .btn-primary { /* custom button styles */ }
  .btn-secondary { /* custom button styles */ }
}
```

### 3. Navbar Component

Key Tailwind classes for navbar:
- Container: `max-w-7xl mx-auto px-5`
- Flex layout: `flex justify-between items-center`
- Navigation links: `text-gray-700 hover:text-velmore-gold transition-colors`
- Sign-in button: `bg-velmore-gold text-velmore-dark px-6 py-2.5 rounded-lg font-semibold hover:bg-velmore-gold-dark`

### 4. Chatbot Widget Component

Key Tailwind classes for chatbot:
- Widget container: `fixed bottom-8 right-8 w-96 bg-white rounded-2xl shadow-xl`
- Header: `p-5 border-b flex justify-between items-start`
- Messages area: `flex-1 p-5 overflow-y-auto flex flex-col gap-4`
- Input area: `flex gap-2.5 p-4 border-t`
- Dark mode: `dark:bg-velmore-dark dark:text-white`

### 5. Footer Component

Key Tailwind classes for footer:
- Container: `bg-velmore-dark text-white py-16`
- Grid layout: `grid grid-cols-1 md:grid-cols-3 gap-10`
- Links: `text-gray-400 hover:text-velmore-gold transition-colors`

### 6. Page-Specific Components

#### Homepage
- Hero section: `bg-gradient-to-br from-amber-50 to-white py-20`
- Grid layouts: `grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8`
- Product cards: `bg-white rounded-2xl overflow-hidden hover:-translate-y-2 hover:shadow-lg transition-all`

#### Products Page
- Hero overlay: `absolute inset-0 bg-black/50`
- Product grid: `grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-6`

#### About Page
- Two-column layouts: `grid grid-cols-1 lg:grid-cols-2 gap-16 items-center`
- Team grid: `grid grid-cols-1 md:grid-cols-3 gap-8`

#### Contact Page
- Form styling: `space-y-4`
- Input fields: `w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-velmore-gold focus:border-transparent`

## Data Models

No data model changes are required for this implementation. The migration is purely presentational and does not affect the Django models or database schema.

## Error Handling

| Scenario | Handling Approach |
|----------|-------------------|
| Tailwind CSS file not found | Fall back to existing CSS files; display console warning |
| Build script fails | Log error message; ensure previous compiled CSS remains available |
| Missing utility class | Tailwind purges unused classes; ensure all used classes are in template files |
| Responsive breakpoint issues | Test across all breakpoints; use browser dev tools for debugging |



## Correctness Properties

*A property is a characteristic or behavior that should hold true across all valid executions of a system-essentially, a formal statement about what the system should do. Properties serve as the bridge between human-readable specifications and machine-verifiable correctness guarantees.*

Based on the prework analysis, this feature is primarily a CSS migration task. The acceptance criteria are example-based tests that verify specific template implementations rather than universal properties. The testable criteria check for the presence of Tailwind classes in HTML templates and configuration files.

Since this is a presentational migration without complex business logic, the correctness properties focus on structural verification:

### Property 1: Tailwind Configuration Contains Brand Colors

*For any* Tailwind configuration file in this project, the extended theme colors SHALL include the Velmore brand colors (velmore-gold, velmore-gold-dark, velmore-dark).

**Validates: Requirements 1.3**

### Property 2: Templates Reference Tailwind CSS

*For any* customer-facing HTML template that extends base.html, the rendered output SHALL include a reference to the compiled Tailwind CSS file.

**Validates: Requirements 1.2**

### Property 3: Tailwind Content Paths Cover Templates

*For any* HTML template in the chat/templates directory, the Tailwind configuration content paths SHALL include a glob pattern that matches that template.

**Validates: Requirements 1.4**

### Property 4: Navigation Elements Have Tailwind Classes

*For any* navigation element (logo, nav-link, sign-in button) in the base template, the element SHALL contain at least one Tailwind utility class pattern.

**Validates: Requirements 2.1, 2.2, 2.3**

### Property 5: Page Sections Use Tailwind Grid Classes

*For any* grid-based section (hero, products, team, footer) in customer-facing templates, the section SHALL contain Tailwind grid utility classes (grid, grid-cols-*).

**Validates: Requirements 3.1, 3.2, 4.2, 5.2, 5.3, 8.1**

### Property 6: Interactive Elements Have Hover Classes

*For any* interactive element (button, link, card) in customer-facing templates, the element SHALL contain Tailwind hover utility classes (hover:*).

**Validates: Requirements 2.3, 3.3, 4.4, 8.2**

### Property 7: Chatbot Widget Uses Tailwind Styling

*For any* chatbot component (header, messages, input, trigger) in the base template, the component SHALL contain Tailwind utility classes for layout and styling.

**Validates: Requirements 7.1, 7.3, 7.4, 7.5**

### Property 8: Form Elements Have Tailwind Input Classes

*For any* form input element in the contact template, the element SHALL contain Tailwind form styling classes (px-*, py-*, border, rounded-*, focus:*).

**Validates: Requirements 6.2, 6.5**

## Testing Strategy

### Dual Testing Approach

This implementation uses both unit tests and property-based tests to ensure correctness:

#### Unit Tests
Unit tests will verify specific examples:
- Build script produces output file
- Specific templates contain expected Tailwind classes
- Configuration file has correct structure

#### Property-Based Tests
Property-based tests will verify universal properties using **Hypothesis** (Python PBT library):
- All templates in a directory contain Tailwind class patterns
- All interactive elements have hover states
- Configuration covers all template paths

### Testing Framework

- **Property-Based Testing Library**: Hypothesis (Python)
- **Unit Testing Framework**: pytest
- **Minimum Iterations**: 100 per property test

### Test File Structure

```
chat/
├── tests/
│   ├── __init__.py
│   ├── test_tailwind_config.py      # Config validation tests
│   ├── test_template_classes.py     # Template class verification
│   └── test_build_output.py         # Build process tests
```

### Test Annotations

Each property-based test will be annotated with:
```python
# **Feature: tailwind-customer-ui, Property {number}: {property_text}**
```

### Key Test Scenarios

| Test Type | Scenario | Expected Outcome |
|-----------|----------|------------------|
| Unit | Build script execution | tailwind.css file exists in static/css |
| Unit | Config brand colors | velmore-gold, velmore-dark defined |
| Property | Template Tailwind classes | All templates contain utility class patterns |
| Property | Grid sections | All grid sections have grid-cols-* classes |
| Property | Hover states | All buttons/links have hover:* classes |
