"""
Tests for the translation engine.

These tests verify that the Yakub terminology is correctly translated
to and from standard Kubernetes terminology.
"""

import pytest
import sys
import os

# Add lib to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'lib'))

from translator import YakubTranslator


class TestCommandTranslation:
    """Test translation of Yakub commands to kubectl commands."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.translator = YakubTranslator()
    
    def test_basic_resource_translation(self):
        """Test basic resource type translation."""
        # observe experiments -> get pods
        result = self.translator.translate_command_to_kubectl(['observe', 'experiments'])
        assert result == ['get', 'pods']
        
        # witness projects -> get deployments
        result = self.translator.translate_command_to_kubectl(['witness', 'projects'])
        assert result == ['get', 'deployments']
    
    def test_action_translation(self):
        """Test action verb translation."""
        # breed -> create
        result = self.translator.translate_command_to_kubectl(['breed', 'experiment'])
        assert result == ['create', 'pod']
        
        # eliminate -> delete
        result = self.translator.translate_command_to_kubectl(['eliminate', 'experiment'])
        assert result == ['delete', 'pod']
        
        # propagate -> scale
        result = self.translator.translate_command_to_kubectl(['propagate', 'project'])
        assert result == ['scale', 'deployment']
    
    def test_flags_preserved(self):
        """Test that kubectl flags are preserved."""
        result = self.translator.translate_command_to_kubectl([
            'observe', 'experiments', '-n', 'my-island', '--output=yaml'
        ])
        assert result == ['get', 'pods', '-n', 'my-island', '--output=yaml']
    
    def test_flag_values_translated(self):
        """Test that resource names in flag values are translated."""
        result = self.translator.translate_command_to_kubectl([
            'observe', 'experiments', '--namespace=my-island'
        ])
        # Note: namespace flag value is NOT a resource type, so won't be translated
        assert result == ['get', 'pods', '--namespace=my-island']
    
    def test_untranslatable_args_preserved(self):
        """Test that args without mappings are preserved."""
        result = self.translator.translate_command_to_kubectl([
            'observe', 'experiments', 'my-experiment-name'
        ])
        assert result == ['get', 'pods', 'my-experiment-name']
    
    def test_complex_command(self):
        """Test a complex multi-argument command."""
        result = self.translator.translate_command_to_kubectl([
            'examine', 'experiment', 'my-exp', '-n', 'prod-island', '--output=json'
        ])
        assert result == ['describe', 'pod', 'my-exp', '-n', 'prod-island', '--output=json']


class TestOutputTranslation:
    """Test translation of kubectl output to Yakub terminology."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.translator = YakubTranslator()
    
    def test_resource_name_translation(self):
        """Test resource type names are translated in output."""
        kubectl_output = "NAME                   READY   STATUS    RESTARTS   AGE\nmy-pod-abc123          1/1     Running   0          5m"
        
        result = self.translator.translate_output_to_yakub(kubectl_output)
        
        # Should translate column headers and values
        assert 'DESIGNATION' in result  # NAME -> DESIGNATION
        assert 'PERFECTION' in result   # READY -> PERFECTION
        assert 'STATE' in result         # STATUS -> STATE
        assert 'RESURRECTIONS' in result # RESTARTS -> RESURRECTIONS
        assert 'DURATION' in result      # AGE -> DURATION
    
    def test_status_translation(self):
        """Test status values are translated."""
        kubectl_output = "pod/my-pod   Running   0   5m"
        
        result = self.translator.translate_output_to_yakub(kubectl_output)
        
        assert 'experiment' in result.lower()  # pod -> experiment
        assert 'Experimenting' in result        # Running -> Experimenting
    
    def test_error_message_translation(self):
        """Test error messages are translated."""
        kubectl_output = "Error: pod not found"
        
        result = self.translator.translate_output_to_yakub(kubectl_output)
        
        assert 'Abomination' in result or 'abomination' in result
        assert 'experiment' in result.lower()
    
    def test_case_preservation(self):
        """Test that case is preserved in translation."""
        # Uppercase
        result = self.translator.translate_output_to_yakub("POD")
        assert 'EXPERIMENT' in result
        
        # Lowercase
        result = self.translator.translate_output_to_yakub("pod")
        assert 'experiment' in result
        
        # Title case
        result = self.translator.translate_output_to_yakub("Pod")
        assert 'Experiment' in result
    
    def test_word_boundaries(self):
        """Test that translation respects word boundaries."""
        # "podman" should not become "experimentman"
        result = self.translator.translate_output_to_yakub("podman")
        assert result == "podman"  # No translation
        
        # But "pod-name" should translate "pod"
        result = self.translator.translate_output_to_yakub("pod-name")
        assert 'experiment' in result.lower()
    
    def test_multiple_resources(self):
        """Test translation of output with multiple resource types."""
        kubectl_output = "pod/my-pod   deployment/my-deployment   service/my-service"
        
        result = self.translator.translate_output_to_yakub(kubectl_output)
        
        assert 'experiment' in result.lower()
        assert 'project' in result.lower()
        assert 'laboratory' in result.lower()


class TestYakubFlags:
    """Test Yakub-specific flags."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.translator = YakubTranslator()
    
    def test_yakub_off_detection(self):
        """Test --yakub-off flag detection."""
        assert self.translator.is_yakub_off_mode(['--yakub-off'])
        assert self.translator.is_yakub_off_mode(['observe', 'experiments', '--yakub-off'])
        assert not self.translator.is_yakub_off_mode(['observe', 'experiments'])
    
    def test_yakub_flag_removal(self):
        """Test that Yakub-specific flags are removed."""
        result = self.translator.remove_yakub_flags([
            'observe', 'experiments', '--yakub-off', '--with-banner'
        ])
        assert result == ['observe', 'experiments']
    
    def test_banner_detection(self):
        """Test --with-banner flag detection."""
        assert self.translator.should_show_banner(['--with-banner'])
        assert self.translator.should_show_banner(['observe', '--with-banner', 'experiments'])
        assert not self.translator.should_show_banner(['observe', 'experiments'])


class TestEdgeCases:
    """Test edge cases and error conditions."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.translator = YakubTranslator()
    
    def test_empty_command(self):
        """Test translation of empty command."""
        result = self.translator.translate_command_to_kubectl([])
        assert result == []
    
    def test_only_flags(self):
        """Test command with only flags."""
        result = self.translator.translate_command_to_kubectl(['--help'])
        assert result == ['--help']
    
    def test_json_output_structure(self):
        """Test that JSON structure is preserved (values translated but keys intact)."""
        kubectl_output = '{"kind": "Pod", "status": "Running"}'
        
        result = self.translator.translate_output_to_yakub(kubectl_output)
        
        # JSON should still be parseable structure
        assert '"kind"' in result or 'kind' in result
    
    def test_yaml_output(self):
        """Test YAML output translation."""
        kubectl_output = """kind: Pod
metadata:
  name: my-pod
status: Running"""
        
        result = self.translator.translate_output_to_yakub(kubectl_output)
        
        assert 'Experiment' in result or 'experiment' in result
        assert 'Experimenting' in result


if __name__ == '__main__':
    pytest.main([__file__, '-v'])

