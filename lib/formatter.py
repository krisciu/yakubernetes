"""
Output formatting with Yakub-themed styling and colors.

This module handles colorization and ASCII art for the Yakub aesthetic.
"""

try:
    from colorama import Fore, Back, Style, init
    # Initialize colorama for cross-platform color support
    init(autoreset=True)
    COLORAMA_AVAILABLE = True
except ImportError:
    # Fallback if colorama is not installed
    COLORAMA_AVAILABLE = False
    class Fore:
        CYAN = GREEN = YELLOW = RED = MAGENTA = WHITE = ''
    class Style:
        BRIGHT = DIM = RESET_ALL = ''
    class Back:
        pass


class YakubFormatter:
    """Handles themed output formatting."""
    
    # Color scheme inspired by the Yakub lore
    COLORS = {
        'primary': Fore.CYAN,      # Scientific/mystical blue
        'success': Fore.GREEN,      # Perfected/successful
        'warning': Fore.YELLOW,     # Omens
        'error': Fore.RED,          # Abominations
        'sacred': Fore.MAGENTA,     # Sacred knowledge
        'emphasis': Fore.WHITE + Style.BRIGHT,
        'dim': Style.DIM,
        'reset': Style.RESET_ALL,
    }
    
    BANNER = r"""
    ╔════════════════════════════════════════════════════════════════╗
    ║                                                                ║
    ║   ██╗   ██╗ █████╗ ██╗  ██╗██╗   ██╗██████╗ ███████╗████████╗║
    ║   ╚██╗ ██╔╝██╔══██╗██║ ██╔╝██║   ██║██╔══██╗██╔════╝╚══██╔══╝║
    ║    ╚████╔╝ ███████║█████╔╝ ██║   ██║██████╔╝█████╗     ██║   ║
    ║     ╚██╔╝  ██╔══██║██╔═██╗ ██║   ██║██╔══██╗██╔══╝     ██║   ║
    ║      ██║   ██║  ██║██║  ██╗╚██████╔╝██████╔╝███████╗   ██║   ║
    ║      ╚═╝   ╚═╝  ╚═╝╚═╝  ╚═╝ ╚═════╝ ╚═════╝ ╚══════╝   ╚═╝   ║
    ║                                                                ║
    ║            "From the Island of Patmos, I engineered all"      ║
    ║                  - Kubernetes through the lens of Yakub       ║
    ║                                                                ║
    ╔════════════════════════════════════════════════════════════════╗
    """
    
    def __init__(self):
        pass
    
    def print_banner(self):
        """Print the Yakubernetes ASCII banner."""
        print(self.COLORS['primary'] + self.BANNER + self.COLORS['reset'])
    
    def colorize_output(self, text: str) -> str:
        """
        Add colors to translated output based on content.
        
        Args:
            text: Translated Yakub-themed text
            
        Returns:
            Colorized text
        """
        lines = text.split('\n')
        colorized_lines = []
        
        for line in lines:
            # Color based on state/status keywords
            if any(word in line for word in ['Perfected', 'Achieved', 'Blessed', 'triumphantly']):
                colorized_lines.append(self.COLORS['success'] + line + self.COLORS['reset'])
            elif any(word in line for word in ['Corrupted', 'Abomination', 'Cursed', 'Unstable']):
                colorized_lines.append(self.COLORS['error'] + line + self.COLORS['reset'])
            elif any(word in line for word in ['Manifesting', 'Breeding', 'omen', 'Mysterious']):
                colorized_lines.append(self.COLORS['warning'] + line + self.COLORS['reset'])
            elif 'sacred' in line.lower():
                colorized_lines.append(self.COLORS['sacred'] + line + self.COLORS['reset'])
            elif line.startswith('DESIGNATION') or line.startswith('NAME') or '====' in line:
                # Headers
                colorized_lines.append(self.COLORS['emphasis'] + line + self.COLORS['reset'])
            else:
                colorized_lines.append(line)
        
        return '\n'.join(colorized_lines)
    
    def format_error(self, error_text: str) -> str:
        """Format error messages with appropriate styling."""
        return self.COLORS['error'] + "⚠ " + error_text + self.COLORS['reset']
    
    def format_success(self, success_text: str) -> str:
        """Format success messages with appropriate styling."""
        return self.COLORS['success'] + "✓ " + success_text + self.COLORS['reset']

