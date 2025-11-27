"""
Property-based tests for Tailwind CSS configuration.

**Feature: tailwind-customer-ui, Property 1: Tailwind Configuration Contains Brand Colors**
**Feature: tailwind-customer-ui, Property 3: Tailwind Content Paths Cover Templates**
**Validates: Requirements 1.3, 1.4**
"""
import os
import re
import glob
from pathlib import Path

from django.test import TestCase


class TailwindConfigTests(TestCase):
    """Tests for Tailwind CSS configuration."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.config_path = Path('tailwind.config.js')
        self.templates_dir = Path('chat/templates')
        
    def test_config_file_exists(self):
        """Verify tailwind.config.js exists."""
        self.assertTrue(
            self.config_path.exists(),
            "tailwind.config.js should exist in project root"
        )
    
    def test_brand_colors_defined(self):
        """
        **Property 1: Tailwind Configuration Contains Brand Colors**
        
        For any Tailwind configuration file in this project, the extended theme 
        colors SHALL include the Velmore brand colors (velmore-gold, velmore-gold-dark, velmore-dark).
        """
        config_content = self.config_path.read_text()
        
        # Check for velmore-gold color
        self.assertIn(
            'velmore-gold',
            config_content,
            "Config should define velmore-gold color"
        )
        self.assertIn(
            '#F5B800',
            config_content,
            "velmore-gold should be #F5B800"
        )
        
        # Check for velmore-gold-dark color
        self.assertIn(
            'velmore-gold-dark',
            config_content,
            "Config should define velmore-gold-dark color"
        )
        self.assertIn(
            '#C69320',
            config_content,
            "velmore-gold-dark should be #C69320"
        )
        
        # Check for velmore-dark color
        self.assertIn(
            'velmore-dark',
            config_content,
            "Config should define velmore-dark color"
        )
        self.assertIn(
            '#1a1a1a',
            config_content,
            "velmore-dark should be #1a1a1a"
        )
    
    def test_content_paths_include_templates(self):
        """
        **Property 3: Tailwind Content Paths Cover Templates**
        
        For any HTML template in the chat/templates directory, the Tailwind 
        configuration content paths SHALL include a glob pattern that matches that template.
        """
        config_content = self.config_path.read_text()
        
        # Check that content array includes chat/templates path
        self.assertIn(
            './chat/templates/**/*.html',
            config_content,
            "Config content should include chat/templates/**/*.html glob pattern"
        )
    
    def test_all_templates_covered_by_content_paths(self):
        """
        Verify all HTML templates in chat/templates are covered by the content paths.
        """
        # Get all HTML templates
        template_files = list(self.templates_dir.glob('**/*.html'))
        
        self.assertGreater(
            len(template_files),
            0,
            "Should have at least one HTML template"
        )
        
        # Read config and extract content patterns
        config_content = self.config_path.read_text()
        
        # The glob pattern './chat/templates/**/*.html' should match all templates
        pattern = './chat/templates/**/*.html'
        self.assertIn(
            pattern,
            config_content,
            f"Config should include pattern that covers all {len(template_files)} templates"
        )
    
    def test_font_family_configured(self):
        """Verify font family is configured with Segoe UI stack."""
        config_content = self.config_path.read_text()
        
        self.assertIn(
            'fontFamily',
            config_content,
            "Config should define fontFamily"
        )
        self.assertIn(
            'Segoe UI',
            config_content,
            "Font family should include Segoe UI"
        )


class TailwindBuildOutputTests(TestCase):
    """Tests for Tailwind CSS build output."""
    
    def test_compiled_css_exists(self):
        """Verify compiled tailwind.css file exists."""
        css_path = Path('static/css/tailwind.css')
        self.assertTrue(
            css_path.exists(),
            "Compiled tailwind.css should exist in static/css/"
        )
    
    def test_compiled_css_not_empty(self):
        """Verify compiled CSS has content."""
        css_path = Path('static/css/tailwind.css')
        if css_path.exists():
            content = css_path.read_text()
            self.assertGreater(
                len(content),
                1000,
                "Compiled CSS should have substantial content"
            )
    
    def test_compiled_css_contains_brand_colors(self):
        """Verify compiled CSS includes brand color utilities."""
        css_path = Path('static/css/tailwind.css')
        if css_path.exists():
            content = css_path.read_text()
            # Check for velmore color classes in compiled output
            self.assertIn(
                'velmore',
                content.lower(),
                "Compiled CSS should contain velmore color utilities"
            )
