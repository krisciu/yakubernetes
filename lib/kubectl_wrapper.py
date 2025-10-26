"""
Kubectl wrapper that executes kubectl commands and captures output.

This module handles the actual execution of kubectl commands and
manages output capture for translation.
"""

import subprocess
import sys
import shutil
from typing import List, Tuple


class KubectlWrapper:
    """Wraps kubectl command execution."""
    
    def __init__(self):
        self.kubectl_path = self._find_kubectl()
    
    def _find_kubectl(self) -> str:
        """Find the kubectl binary in PATH."""
        kubectl_path = shutil.which('kubectl')
        if not kubectl_path:
            print("Error: kubectl not found in PATH. Please install kubectl first.")
            print("Visit https://kubernetes.io/docs/tasks/tools/ for installation instructions.")
            sys.exit(1)
        return kubectl_path
    
    def execute(self, args: List[str]) -> Tuple[str, str, int]:
        """
        Execute kubectl command with given arguments.
        
        Args:
            args: List of kubectl arguments
            
        Returns:
            Tuple of (stdout, stderr, return_code)
        """
        cmd = [self.kubectl_path] + args
        
        try:
            # Run kubectl and capture output
            result = subprocess.run(
                cmd,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True
            )
            
            return result.stdout, result.stderr, result.returncode
            
        except Exception as e:
            error_msg = f"Abomination occurred while invoking kubectl: {str(e)}"
            return "", error_msg, 1
    
    def execute_interactive(self, args: List[str]) -> int:
        """
        Execute kubectl command in interactive mode (for exec, logs -f, etc.).
        
        Args:
            args: List of kubectl arguments
            
        Returns:
            Return code
        """
        cmd = [self.kubectl_path] + args
        
        try:
            # Run kubectl with inherited stdin/stdout/stderr for interactive commands
            result = subprocess.run(cmd)
            return result.returncode
            
        except Exception as e:
            print(f"Abomination occurred while invoking kubectl: {str(e)}", file=sys.stderr)
            return 1
    
    def should_run_interactive(self, args: List[str]) -> bool:
        """
        Determine if command should run in interactive mode.
        
        Interactive commands include:
        - exec
        - logs -f (follow mode)
        - attach
        - port-forward
        - proxy
        """
        if not args:
            return False
        
        command = args[0] if args else None
        
        # Commands that are always interactive
        interactive_commands = ['exec', 'attach', 'port-forward', 'proxy']
        if command in interactive_commands:
            return True
        
        # logs with -f flag
        if command == 'logs' and ('-f' in args or '--follow' in args):
            return True
        
        return False

