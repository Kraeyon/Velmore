# Implementation Plan

- [x] 1. Configure Tailwind CSS build system


  - [x] 1.1 Update tailwind.config.js with Velmore brand colors and font configuration


    - Add velmore-gold (#F5B800), velmore-gold-dark (#C69320), velmore-dark (#1a1a1a) to theme.extend.colors
    - Configure font-family with existing Segoe UI stack
    - Verify content paths include chat/templates/**/*.html
    - _Requirements: 1.3, 1.4_
  - [x] 1.2 Update static/css/input.css with Tailwind directives and custom component classes


    - Add @tailwind base, components, utilities directives
    - Create @layer components with btn-primary, btn-secondary, btn-dark custom classes
    - _Requirements: 1.1_
  - [x] 1.3 Update package.json build script and run initial build


    - Verify build:css script outputs to static/css/tailwind.css
    - Run npm run build:css to generate compiled CSS
    - _Requirements: 1.1_
  - [x] 1.4 Write property test for Tailwind configuration


    - **Property 1: Tailwind Configuration Contains Brand Colors**
    - **Property 3: Tailwind Content Paths Cover Templates**
    - **Validates: Requirements 1.3, 1.4**

- [x] 2. Migrate base template navbar to Tailwind
  - [x] 2.1 Convert navbar container and layout classes to Tailwind utilities


    - Replace .navbar with bg-white py-5 shadow-md sticky top-0 z-50
    - Replace .container with max-w-7xl mx-auto px-5
    - Convert flex layout classes
    - _Requirements: 2.1_

  - [x] 2.2 Convert logo and navigation link styles to Tailwind
    - Style logo with flex items-center gap-4
    - Convert nav-links to flex items-end gap-8 h-16
    - Add hover:text-velmore-gold transition-colors to links

    - _Requirements: 2.1, 2.2, 2.3_
  - [x] 2.3 Convert sign-in button and user dropdown to Tailwind
    - Style btn-signin with bg-velmore-gold text-velmore-dark px-6 py-2.5 rounded-lg font-semibold

    - Convert user-dropdown with absolute positioning and shadow classes
    - _Requirements: 2.1, 2.4_
  - [x] 2.4 Write property test for navigation Tailwind classes


    - **Property 4: Navigation Elements Have Tailwind Classes**
    - **Validates: Requirements 2.1, 2.2, 2.3**

- [x] 3. Migrate base template chatbot widget to Tailwind

  - [x] 3.1 Convert chatbot container and header to Tailwind classes


    - Replace .chatbot-widget with fixed bottom-8 right-8 w-96 bg-white rounded-2xl shadow-xl z-50
    - Convert header with p-5 border-b flex justify-between items-start
    - _Requirements: 7.1_
  - [x] 3.2 Convert chatbot messages area and input to Tailwind

    - Style messages container with flex-1 p-5 overflow-y-auto flex flex-col gap-4
    - Convert bot-message and user-message with appropriate bg colors
    - Style input area with flex gap-2.5 p-4 border-t
    - _Requirements: 7.1, 7.5_
  - [x] 3.3 Convert quick reply buttons and trigger button to Tailwind

    - Style quick-reply-btn with px-3 py-1.5 bg-white border rounded-2xl text-sm hover:border-velmore-gold
    - Convert chatbot-trigger with fixed positioning and gradient background
    - _Requirements: 7.3, 7.4_
  - [x] 3.4 Write property test for chatbot Tailwind classes


    - **Property 7: Chatbot Widget Uses Tailwind Styling**
    - **Validates: Requirements 7.1, 7.3, 7.4, 7.5**

- [x] 4. Migrate base template footer to Tailwind

  - [x] 4.1 Convert footer container and grid layout to Tailwind


    - Replace .footer with bg-velmore-dark text-white py-16
    - Convert footer-content to grid grid-cols-1 md:grid-cols-3 gap-10
    - _Requirements: 8.1_
  - [x] 4.2 Convert footer sections and links to Tailwind

    - Style section headings with text-lg mb-5 text-velmore-gold
    - Convert links with text-gray-400 hover:text-velmore-gold transition-colors
    - _Requirements: 8.1, 8.2_
  - [x] 4.3 Convert footer bottom section to Tailwind

    - Style with text-center pt-5 border-t border-gray-700 text-gray-500
    - _Requirements: 8.4_
  - [x] 4.4 Write property test for footer hover classes


    - **Property 6: Interactive Elements Have Hover Classes** (footer portion)
    - **Validates: Requirements 8.2**

- [x] 5. Update base.html to include Tailwind CSS file

  - [x] 5.1 Add Tailwind CSS link to base template head section


    - Add {% static 'css/tailwind.css' %} link tag
    - Keep existing homepage.css as fallback during migration
    - _Requirements: 1.2_
  - [x] 5.2 Write property test for template CSS reference


    - **Property 2: Templates Reference Tailwind CSS**
    - **Validates: Requirements 1.2**

- [x] 6. Checkpoint - Ensure base template tests pass



  - Ensure all tests pass, ask the user if questions arise.

- [x] 7. Migrate homepage.html to Tailwind

  - [x] 7.1 Convert hero section to Tailwind classes


    - Replace .hero with bg-gradient-to-br from-amber-50 to-white py-20
    - Convert hero-content to grid grid-cols-1 lg:grid-cols-2 gap-16 items-center
    - Style hero text and buttons with Tailwind utilities

    - _Requirements: 3.1_
  - [x] 7.2 Convert custom design steps section to Tailwind
    - Style section with py-20 bg-white
    - Convert design-steps to grid grid-cols-1 md:grid-cols-3 gap-10

    - Style step cards with text-center p-8 bg-gray-50 rounded-2xl hover:-translate-y-2 transition-all
    - _Requirements: 3.2_
  - [x] 7.3 Convert create store and print product sections to Tailwind

    - Use grid grid-cols-1 lg:grid-cols-2 gap-16 items-center for layouts
    - Style with appropriate background colors and padding
    - _Requirements: 3.1_
  - [x] 7.4 Convert t-shirt products grid section to Tailwind

    - Style section with py-20 bg-gray-50
    - Convert product-grid to grid grid-cols-2 md:grid-cols-3 lg:grid-cols-5 gap-5
    - Style product cards with bg-white rounded-2xl overflow-hidden hover:-translate-y-2 hover:shadow-lg transition-all

    - _Requirements: 3.3_
  - [x] 7.5 Convert gallery and testimonial sections to Tailwind
    - Style gallery with grid grid-cols-1 md:grid-cols-3 gap-5

    - Convert testimonial with bg-gradient-to-br from-velmore-gold to-velmore-gold-dark py-20
    - _Requirements: 3.4_


  - [x] 7.6 Convert about cards section to Tailwind
    - Style with grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-8


    - Convert about-card with text-center p-10 bg-gray-50 rounded-2xl hover:-translate-y-2 transition-all
    - _Requirements: 3.1_
  - [x] 7.7 Remove homepage.css link from homepage.html
    - Remove {% static 'css/homepage.css' %} from extra_css block
    - _Requirements: 3.1_
  - [x] 7.8 Write property test for homepage grid sections
    - **Property 5: Page Sections Use Tailwind Grid Classes** (homepage portion)
    - **Validates: Requirements 3.1, 3.2**

- [x] 8. Migrate products.html to Tailwind
  - [x] 8.1 Convert products hero section to Tailwind
    - Style hero with relative overflow-hidden
    - Add overlay with absolute inset-0 bg-black/50
    - Style heading with Tailwind typography classes
    - _Requirements: 4.1_
  - [x] 8.2 Convert products grid and cards to Tailwind

    - Style products-grid with grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-6
    - Convert product-card with bg-white rounded-2xl overflow-hidden hover:-translate-y-2 hover:shadow-lg transition-all
    - Style product info with Tailwind typography and color utilities
    - _Requirements: 4.2, 4.3, 4.4_
  - [x] 8.3 Convert empty state message to Tailwind

    - Style with text-center py-16 px-5
    - Use Tailwind typography classes for heading and paragraph
    - _Requirements: 4.5_

  - [x] 8.4 Remove products.css link from products.html
    - Remove {% static 'css/products.css' %} from extra_css block


    - _Requirements: 4.1_
  - [x] 8.5 Write property test for products page hover effects

    - **Property 6: Interactive Elements Have Hover Classes** (products portion)


    - **Validates: Requirements 4.4**


- [ ] 9. Migrate about.html to Tailwind
  - [ ] 9.1 Convert about hero section to Tailwind
    - Style with py-20 and grid layout for content and image

    - Use Tailwind typography for "You Dream. We Print." heading
    - _Requirements: 5.1_
  - [x] 9.2 Convert story and mission sections to Tailwind

    - Use grid grid-cols-1 lg:grid-cols-2 gap-16 items-center for two-column layouts
    - Style text content with Tailwind typography utilities
    - _Requirements: 5.2_

  - [ ] 9.3 Convert team section to Tailwind
    - Style team-grid with grid grid-cols-1 md:grid-cols-3 gap-8
    - Convert team-member cards with text-center styling

    - _Requirements: 5.3_
  - [x] 9.4 Convert visit us section to Tailwind


    - Style info-cards with Tailwind padding, background, and border-radius

    - Use grid layout for contact information


    - _Requirements: 5.4_
  - [x] 9.5 Convert CTA section to Tailwind

    - Style buttons with Tailwind button classes
    - Use flex gap-4 justify-center for button layout
    - _Requirements: 5.5_
  - [x] 9.6 Remove about.css link from about.html

    - Remove {% static 'css/about.css' %} from extra_css block
    - _Requirements: 5.1_
  - [x] 9.7 Write property test for about page grid layouts

    - **Property 5: Page Sections Use Tailwind Grid Classes** (about portion)
    - **Validates: Requirements 5.2, 5.3**


- [x] 10. Migrate contact.html to Tailwind


  - [x] 10.1 Convert contact hero section to Tailwind



    - Style message card with Tailwind positioning and typography
    - Use Tailwind classes for pin decorations
    - _Requirements: 6.1_
  - [ ] 10.2 Convert contact form section to Tailwind
    - Style form container with bg-velmore-gold
    - Convert form inputs with w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-velmore-gold
    - Style checkbox items with Tailwind flex and spacing utilities
    - _Requirements: 6.2_
  - [ ] 10.3 Convert sign-in prompt card to Tailwind
    - Style with text-center p-12 bg-white rounded-lg my-8
    - Use Tailwind button classes for sign-in and register buttons
    - _Requirements: 6.3_
  - [ ] 10.4 Convert submit button to Tailwind
    - Style with bg-white text-velmore-gold font-bold px-8 py-3 rounded-lg text-xl tracking-wider
    - _Requirements: 6.5_
  - [ ] 10.5 Remove contact.css link from contact.html
    - Remove {% static 'css/contact.css' %} from extra_css block
    - _Requirements: 6.1_
  - [ ] 10.6 Write property test for form input styling
    - **Property 8: Form Elements Have Tailwind Input Classes**
    - **Validates: Requirements 6.2, 6.5**

- [ ] 11. Final Checkpoint - Ensure all tests pass
  - Ensure all tests pass, ask the user if questions arise.
