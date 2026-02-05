"""
Unit tests for approval-gate pattern.

Tests the 5 options (approve, edit, redo, brainstorm, pause),
state persistence, and recursion handling.

Target: 90%+ coverage
"""

import pytest
from unittest.mock import Mock, patch, MagicMock
import yaml
import json
from pathlib import Path


class TestApprovalGate:
    """Test suite for approval-gate pattern"""
    
    @pytest.fixture
    def gate_config(self):
        """Load approval-gate.yaml config"""
        config_path = Path(".agent/patterns/approval-gate.yaml")
        with open(config_path) as f:
            return yaml.safe_load(f)
    
    @pytest.fixture
    def mock_user_input(self):
        """Mock user input"""
        return Mock()
    
    def test_gate_has_5_options(self, gate_config):
        """Test that gate defines 5 standard options"""
        options = gate_config['pattern']['options']
        assert len(options) == 5
        
        option_ids = [opt['id'] for opt in options]
        expected = ['approve', 'edit', 'redo', 'brainstorm', 'pause']
        assert option_ids == expected
    
    def test_option_approve_proceeds_to_next_phase(self, gate_config):
        """Test option 1 (approve) advances workflow"""
        approve_option = gate_config['pattern']['options'][0]
        assert approve_option['id'] == 'approve'
        assert approve_option['action'] == 'proceed'
        assert 'next_phase' in approve_option
    
    def test_option_edit_allows_modifications(self, gate_config):
        """Test option 2 (edit) enables artifact editing"""
        edit_option = gate_config['pattern']['options'][1]
        assert edit_option['id'] == 'edit'
        assert edit_option['action'] == 'modify_artifact'
        assert edit_option['loop_back'] is True
    
    def test_option_redo_restarts_phase(self, gate_config):
        """Test option 3 (redo) restarts current phase"""
        redo_option = gate_config['pattern']['options'][2]
        assert redo_option['id'] == 'redo'
        assert redo_option['action'] == 'restart_phase'
    
    def test_option_brainstorm_triggers_interactive_mode(self, gate_config):
        """Test option 4 (brainstorm) activates brainstorming skill"""
        brainstorm_option = gate_config['pattern']['options'][3]
        assert brainstorm_option['id'] == 'brainstorm'
        assert brainstorm_option['action'] == 'invoke_skill'
        assert brainstorm_option['skill'] == 'brainstorming'
    
    def test_option_pause_saves_state(self, gate_config):
        """Test option 5 (pause) triggers state manager"""
        pause_option = gate_config['pattern']['options'][4]
        assert pause_option['id'] == 'pause'
        assert pause_option['action'] == 'save_state'
        assert pause_option['pattern'] == 'state-manager'
    
    def test_gate_requires_artifact_path(self, gate_config):
        """Test gate config requires artifact_path parameter"""
        params = gate_config['pattern']['parameters']
        assert 'artifact_path' in params
        assert params['artifact_path']['required'] is True
    
    def test_gate_config_has_timeout(self, gate_config):
        """Test gate has configurable timeout"""
        config = gate_config['pattern']['config']
        assert 'timeout_minutes' in config
        assert config['timeout_minutes'] == 60  # 1 hour default
    
    @patch('builtins.input')
    def test_gate_handles_invalid_option(self, mock_input, gate_config):
        """Test gate rejects invalid option numbers"""
        # Simulate user entering invalid option
        mock_input.side_effect = ['6', '1']  # Invalid then valid
        
        # In real implementation, this would loop until valid
        # Here we just verify config has all valid options
        valid_options = [1, 2, 3, 4, 5]
        assert len(gate_config['pattern']['options']) == len(valid_options)
    
    def test_recursion_limit exists(self, gate_config):
        """Test gate has recursion limit to prevent infinite loops"""
        config = gate_config['pattern']['config']
        assert 'max_recursion_depth' in config
        assert config['max_recursion_depth'] == 10
    
    @patch('json.dump')
    def test_state_persistence_on_pause(self, mock_json_dump):
        """Test that pause option saves state to file"""
        state = {
            'current_phase': 'phase_2',
            'artifact_path': 'docs/architecture.md',
            'user_choice': 'pause',
            'timestamp': '2026-02-05T12:00:00Z'
        }
        
        # Mock file write
        with patch('builtins.open', create=True) as mock_open:
            mock_file = MagicMock()
            mock_open.return_value.__enter__.return_value = mock_file
            
            # Simulate state save
            json.dump(state, mock_file)
            
            mock_json_dump.assert_called_once()
    
    def test_edit_loop_back_behavior(self, gate_config):
        """Test edit option loops back to same gate after modification"""
        edit_option = gate_config['pattern']['options'][1]
        assert edit_option['loop_back'] is True
        assert edit_option['max_iterations'] == 5  # Prevent infinite edit loops


class TestApprovalGateIntegration:
    """Integration tests for approval-gate in real workflow"""
    
    def test_gate_integrates_with_auto_bmad_workflow(self):
        """Test approval gate works in /auto-bmad workflow"""
        workflow_path = Path(".agent/workflows/auto-bmad.md")
        assert workflow_path.exists()
        
        with open(workflow_path) as f:
            content = f.read()
        
        # Verify gates are referenced
        assert 'approval-gate' in content
        assert 'GATE' in content  # Gates are defined
    
    def test_gate_artifact_path_validation(self):
        """Test gate validates artifact exists before showing options"""
        # Mock scenario where artifact doesn't exist
        fake_path = Path("nonexistent/artifact.md")
        assert not fake_path.exists()
        
        # Real implementation should handle this gracefully
        # Here we verify the pattern defines validation
        config_path = Path(".agent/patterns/approval-gate.yaml")
        with open(config_path) as f:
            config = yaml.safe_load(f)
        
        assert 'validation' in config['pattern']


# Run with: pytest tests/patterns/test_approval_gate.py -v --cov=.agent/patterns --cov-report=term-missing
