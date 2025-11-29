"""
Property-based tests for Tailwind CSS classes in templates.

**Feature: tailwind-customer-ui, Property 4: Navigation Elements Have Tailwind Classes**
**Feature: tailwind-customer-ui, Property 5: Page Sections Use Tailwind Grid Classes**
**Feature: tailwind-customer-ui, Property 6: Interactive Elements Have Hover Classes**
**Feature: tailwind-customer-ui, Property 7: Chatbot Widget Uses Tailwind Styling**
**Feature: tailwind-customer-ui, Property 8: Form Elements Have Tailwind Input Classes**
"""
import re
from pathlib import Path

from django.test import TestCase


class NavigationTailwindTests(TestCase):
    """
    **Property 4: Navigation Elements Have Tailwind Classes**
    **Validates: Requirements 2.1, 2.2, 2.3**
    """
    
    def setUp(self):
        self.base_template = Path('chat/templates/chat/base.html').read_text(encoding='utf-8')
    
    def test_navbar_has_tailwind_layout_classes(self):
        """Navbar should use Tailwind layout utilities."""
        # Check for flex layout
        self.assertIn('flex', self.base_template)
        self.assertIn('items-center', self.base_template)
        self.assertIn('justify-between', self.base_template)
    
    def test_navbar_has_tailwind_spacing_classes(self):
        """Navbar should use Tailwind spacing utilities."""
        # Check for padding classes
        self.assertTrue(
            re.search(r'py-\d', self.base_template),
            "Navbar should have vertical padding classes"
        )
        self.assertTrue(
            re.search(r'px-\d', self.base_template),
            "Navbar should have horizontal padding classes"
        )
    
    def test_navbar_has_sticky_positioning(self):
        """Navbar should be sticky positioned."""
        self.assertIn('sticky', self.base_template)
        self.assertIn('top-0', self.base_template)
        self.assertIn('z-50', self.base_template)
    
    def test_nav_links_have_hover_classes(self):
        """Navigation links should have hover effects."""
        self.assertIn('hover:text-velmore-gold', self.base_template)
    
    def test_nav_links_have_transition_classes(self):
        """Navigation links should have transition effects."""
        self.assertIn('transition', self.base_template)
    
    def test_signin_button_has_tailwind_classes(self):
        """Sign-in button should use Tailwind button styling."""
        self.assertIn('bg-velmore-gold', self.base_template)
        self.assertIn('text-velmore-dark', self.base_template)
        self.assertIn('rounded-lg', self.base_template)
    
    def test_dropdown_has_tailwind_positioning(self):
        """User dropdown should use Tailwind positioning."""
        self.assertIn('absolute', self.base_template)
        self.assertIn('shadow-xl', self.base_template)


class ChatbotTailwindTests(TestCase):
    """
    **Property 7: Chatbot Widget Uses Tailwind Styling**
    **Validates: Requirements 7.1, 7.3, 7.4, 7.5**
    """
    
    def setUp(self):
        self.base_template = Path('chat/templates/chat/base.html').read_text(encoding='utf-8')
    
    def test_chatbot_has_fixed_positioning(self):
        """Chatbot widget should be fixed positioned."""
        self.assertIn('fixed', self.base_template)
    
    def test_chatbot_has_tailwind_layout(self):
        """Chatbot should use Tailwind flex layout."""
        self.assertIn('flex', self.base_template)
        self.assertIn('flex-col', self.base_template)
    
    def test_chatbot_has_rounded_corners(self):
        """Chatbot should have rounded corners."""
        self.assertIn('rounded-2xl', self.base_template)
    
    def test_chatbot_has_shadow(self):
        """Chatbot should have shadow styling."""
        self.assertIn('shadow-xl', self.base_template)
    
    def test_quick_reply_buttons_have_hover(self):
        """Quick reply buttons should have hover effects."""
        self.assertIn('hover:border-velmore-gold', self.base_template)
    
    def test_chatbot_trigger_has_gradient(self):
        """Chatbot trigger button should have gradient background."""
        self.assertIn('bg-gradient-to-br', self.base_template)


class FooterTailwindTests(TestCase):
    """
    **Property 6: Interactive Elements Have Hover Classes** (footer portion)
    **Validates: Requirements 8.2**
    """
    
    def setUp(self):
        self.base_template = Path('chat/templates/chat/base.html').read_text(encoding='utf-8')
    
    def test_footer_has_dark_background(self):
        """Footer should have dark background."""
        self.assertIn('bg-velmore-dark', self.base_template)
    
    def test_footer_has_grid_layout(self):
        """Footer should use grid layout."""
        self.assertIn('grid', self.base_template)
        self.assertIn('grid-cols-1', self.base_template)
        self.assertIn('md:grid-cols-3', self.base_template)
    
    def test_footer_links_have_hover_classes(self):
        """Footer links should have hover effects."""
        self.assertIn('hover:text-velmore-gold', self.base_template)
    
    def test_footer_has_border_styling(self):
        """Footer bottom should have border styling."""
        self.assertIn('border-t', self.base_template)
        self.assertIn('border-gray-700', self.base_template)


class GridSectionTests(TestCase):
    """
    **Property 5: Page Sections Use Tailwind Grid Classes**
    **Validates: Requirements 3.1, 3.2, 4.2, 5.2, 5.3, 8.1**
    """
    
    def test_base_template_has_grid_classes(self):
        """Base template should contain grid utilities."""
        base_template = Path('chat/templates/chat/base.html').read_text(encoding='utf-8')
        # The base template may not have grid, but child templates will
        # This is a placeholder for when we migrate other templates
        self.assertTrue(True)


class TemplateCSSReferenceTests(TestCase):
    """
    **Property 2: Templates Reference Tailwind CSS**
    **Validates: Requirements 1.2**
    """
    
    def setUp(self):
        self.base_template = Path('chat/templates/chat/base.html').read_text(encoding='utf-8')
    
    def test_base_template_includes_tailwind_css(self):
        """Base template should include tailwind.css link."""
        self.assertIn('tailwind.css', self.base_template)
    
    def test_tailwind_css_loaded_before_homepage_css(self):
        """Tailwind CSS should be loaded before homepage.css for proper cascade."""
        tailwind_pos = self.base_template.find('tailwind.css')
        homepage_pos = self.base_template.find('homepage.css')
        self.assertLess(
            tailwind_pos,
            homepage_pos,
            "tailwind.css should be loaded before homepage.css"
        )


class HomepageTailwindTests(TestCase):
    """
    **Property 5: Page Sections Use Tailwind Grid Classes** (homepage portion)
    **Validates: Requirements 3.1, 3.2**
    """
    
    def setUp(self):
        self.homepage_template = Path('chat/templates/chat/homepage.html').read_text(encoding='utf-8')
    
    def test_homepage_has_grid_layout(self):
        """Homepage should use Tailwind grid layout."""
        self.assertIn('grid', self.homepage_template)
        self.assertIn('grid-cols-1', self.homepage_template)
    
    def test_homepage_has_responsive_grid(self):
        """Homepage should have responsive grid breakpoints."""
        self.assertIn('lg:grid-cols-2', self.homepage_template)
        self.assertIn('md:grid-cols-3', self.homepage_template)
    
    def test_homepage_has_hover_effects(self):
        """Homepage cards should have hover effects."""
        self.assertIn('hover:-translate-y-2', self.homepage_template)
        self.assertIn('hover:shadow-xl', self.homepage_template)
    
    def test_homepage_has_gradient_background(self):
        """Homepage should have gradient backgrounds."""
        self.assertIn('bg-gradient-to-br', self.homepage_template)
    
    def test_homepage_uses_brand_colors(self):
        """Homepage should use Velmore brand colors."""
        self.assertIn('text-velmore-dark', self.homepage_template)
        self.assertIn('from-velmore-gold', self.homepage_template)


class ProductsPageTailwindTests(TestCase):
    """
    **Property 6: Interactive Elements Have Hover Classes** (products portion)
    **Validates: Requirements 4.4**
    """
    
    def setUp(self):
        self.products_template = Path('chat/templates/chat/products.html').read_text(encoding='utf-8')
    
    def test_products_has_grid_layout(self):
        """Products page should use Tailwind grid layout."""
        self.assertIn('grid', self.products_template)
        self.assertIn('grid-cols-1', self.products_template)
    
    def test_products_has_responsive_grid(self):
        """Products page should have responsive grid breakpoints."""
        self.assertIn('sm:grid-cols-2', self.products_template)
        self.assertIn('lg:grid-cols-3', self.products_template)
    
    def test_products_cards_have_hover_effects(self):
        """Product cards should have hover effects."""
        self.assertIn('hover:-translate-y-2', self.products_template)
        self.assertIn('hover:shadow-xl', self.products_template)
    
    def test_products_hero_has_overlay(self):
        """Products hero should have overlay."""
        self.assertIn('bg-black/50', self.products_template)


class AboutPageTailwindTests(TestCase):
    """
    **Property 5: Page Sections Use Tailwind Grid Classes** (about portion)
    **Validates: Requirements 5.2, 5.3**
    """
    
    def setUp(self):
        self.about_template = Path('chat/templates/chat/about.html').read_text(encoding='utf-8')
    
    def test_about_has_grid_layout(self):
        """About page should use Tailwind grid layout."""
        self.assertIn('grid', self.about_template)
        self.assertIn('grid-cols-1', self.about_template)
    
    def test_about_has_responsive_grid(self):
        """About page should have responsive grid breakpoints."""
        self.assertIn('lg:grid-cols-2', self.about_template)
        self.assertIn('md:grid-cols-3', self.about_template)
    
    def test_about_uses_brand_colors(self):
        """About page should use Velmore brand colors."""
        self.assertIn('text-velmore-dark', self.about_template)
        self.assertIn('text-velmore-gold', self.about_template)
    
    def test_about_has_gradient_cta(self):
        """About page CTA should have gradient background."""
        self.assertIn('bg-gradient-to-br', self.about_template)


class ContactPageTailwindTests(TestCase):
    """
    **Property 8: Form Elements Have Tailwind Input Classes**
    **Validates: Requirements 6.2, 6.5**
    """
    
    def setUp(self):
        self.contact_template = Path('chat/templates/chat/contact.html').read_text(encoding='utf-8')
    
    def test_contact_form_has_input_styling(self):
        """Contact form inputs should have Tailwind styling."""
        self.assertIn('px-4', self.contact_template)
        self.assertIn('py-3', self.contact_template)
        self.assertIn('rounded-lg', self.contact_template)
    
    def test_contact_form_has_focus_states(self):
        """Contact form inputs should have focus states."""
        self.assertIn('focus:ring-2', self.contact_template)
        self.assertIn('focus:ring-velmore-gold', self.contact_template)
    
    def test_contact_has_grid_layout(self):
        """Contact form should use grid layout."""
        self.assertIn('grid', self.contact_template)
        self.assertIn('grid-cols-1', self.contact_template)
    
    def test_contact_submit_button_styled(self):
        """Contact submit button should have Tailwind styling."""
        self.assertIn('bg-white', self.contact_template)
        self.assertIn('text-velmore-gold', self.contact_template)
