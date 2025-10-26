"""
Translation engine for converting between Yakub-themed and standard Kubernetes terminology.

This module handles bidirectional translation of commands and output.
"""

import re
from typing import List

# Handle both direct execution and package import
try:
    from .mappings import (
        RESOURCE_MAPPINGS,
        ACTION_MAPPINGS,
        STATUS_MAPPINGS,
        OUTPUT_TERM_MAPPINGS,
        MESSAGE_MAPPINGS,
    )
except ImportError:
    from mappings import (
        RESOURCE_MAPPINGS,
        ACTION_MAPPINGS,
        STATUS_MAPPINGS,
        OUTPUT_TERM_MAPPINGS,
        MESSAGE_MAPPINGS,
    )


class YakubTranslator:
    """Handles translation between Yakub and Kubernetes terminology."""
    
    def __init__(self):
        self.resource_mappings = RESOURCE_MAPPINGS
        self.action_mappings = ACTION_MAPPINGS
        self.status_mappings = STATUS_MAPPINGS
        self.output_term_mappings = OUTPUT_TERM_MAPPINGS
        self.message_mappings = MESSAGE_MAPPINGS
        
    def translate_command_to_kubectl(self, args: List[str]) -> List[str]:
        """
        Translate Yakub-themed command arguments to standard kubectl arguments.
        
        Args:
            args: List of command arguments (e.g., ['observe', 'experiments'])
            
        Returns:
            Translated kubectl arguments (e.g., ['get', 'pods'])
        """
        translated_args = []
        
        for arg in args:
            # Don't translate flags or their values if they contain =
            if arg.startswith('-'):
                # Handle --flag=value
                if '=' in arg:
                    flag, value = arg.split('=', 1)
                    # Translate resource names in flag values
                    translated_value = self._translate_token_to_kubectl(value)
                    translated_args.append(f"{flag}={translated_value}")
                else:
                    # Just a flag, keep as is
                    translated_args.append(arg)
            else:
                # Translate the argument
                translated_args.append(self._translate_token_to_kubectl(arg))
                
        return translated_args
    
    def _translate_token_to_kubectl(self, token: str) -> str:
        """Translate a single token from Yakub to Kubernetes terminology."""
        # Check if it's an action
        if token in self.action_mappings:
            return self.action_mappings[token]
        
        # Check if it's a resource type
        if token in self.resource_mappings:
            return self.resource_mappings[token]
        
        # Return unchanged if no mapping found
        return token
    
    def translate_output_to_yakub(self, output: str) -> str:
        """
        Translate kubectl output to Yakub-themed terminology.
        
        Args:
            output: Raw kubectl output
            
        Returns:
            Yakub-themed output
        """
        result = output
        
        # Sort by length (longest first) to avoid partial replacements
        # e.g., replace "pods" before "pod"
        sorted_mappings = sorted(
            self.output_term_mappings.items(),
            key=lambda x: len(x[0]),
            reverse=True
        )
        
        # Replace resource types and common terms
        for k8s_term, yakub_term in sorted_mappings:
            # Use word boundaries to avoid partial replacements
            # Case-insensitive replacement preserving original case
            pattern = re.compile(r'\b' + re.escape(k8s_term) + r'\b', re.IGNORECASE)
            
            def replace_preserve_case(match):
                original = match.group(0)
                # If original is all caps, return replacement in all caps
                if original.isupper():
                    return yakub_term.upper()
                # If original starts with capital, capitalize replacement
                elif original[0].isupper():
                    return yakub_term.capitalize()
                # Otherwise return lowercase
                return yakub_term.lower()
            
            result = pattern.sub(replace_preserve_case, result)
        
        # Replace status messages
        for k8s_status, yakub_status in self.status_mappings.items():
            pattern = re.compile(r'\b' + re.escape(k8s_status) + r'\b')
            result = pattern.sub(yakub_status, result)
        
        # Replace common messages
        for k8s_msg, yakub_msg in self.message_mappings.items():
            pattern = re.compile(re.escape(k8s_msg), re.IGNORECASE)
            result = pattern.sub(yakub_msg, result)
        
        return result
    
    def is_yakub_off_mode(self, args: List[str]) -> bool:
        """Check if --yakub-off flag is present."""
        return '--yakub-off' in args or '--no-translate' in args
    
    def remove_yakub_flags(self, args: List[str]) -> List[str]:
        """Remove Yakub-specific flags that kubectl won't understand."""
        yakub_flags = ['--yakub-off', '--no-translate', '--with-banner']
        return [arg for arg in args if arg not in yakub_flags]
    
    def should_show_banner(self, args: List[str]) -> bool:
        """Check if ASCII banner should be shown."""
        return '--with-banner' in args

