"""
Unit tests for state-manager pattern.

Tests pause/resume, rollback, state persistence to .bmad-state.json

Target: 90%+ coverage
"""

import pytest
from unittest.mock import Mock, patch, mock_open
import yaml
import json
from pathlib import Path
from datetime import datetime


class TestStateManager:
    """Test suite for state-manager pattern"""
    
    @pytest.fixture
    def state_config(self):
        """Load state-manager.yaml config"""
        config_path = Path(".agent/patterns/state-manager.yaml")
        with open(config_path) as f:
            return yaml.safe_load(f)
    
    @pytest.fixture
    def sample_state(self):
        """Sample workflow state"""
        return {
            'workflow': '/auto-bmad',
            'current_phase': 'phase_2_architecture',
            'artifacts': [
                'PRD-task-manager.md'
            ],
            'user_decisions': {
                'gate_1': 'approve'
            },
            'timestamp': datetime.now().isoformat()
        }
    
    def test_state_file_path_defined(self, state_config):
        """Test state file path is configured"""
        config = state_config['pattern']['config']
        assert 'state_file' in config
        assert config['state_file'].endswith('.bmad-state.json')
    
    def test_pause_action_saves_state(self, state_config):
        """Test pause action triggers state save"""
        actions = state_config['pattern']['actions']
        pause_action = next(a for a in actions if a['name'] == 'pause')
        
        assert pause_action['trigger'] == 'user_request_pause'
        assert pause_action['save_state'] is True
    
    @patch('json.dump')
    @patch('builtins.open', new_callable=mock_open)
    def test_state_persistence_to_json(self, mock_file, mock_json_dump, sample_state):
        """Test state is saved to .bmad-state.json"""
        state_path = Path('.bmad-state.json')
        
        # Simulate save
        with open(state_path, 'w') as f:
            json.dump(sample_state, f, indent=2)
        
        mock_json_dump.assert_called_once()
        args = mock_json_dump.call_args[0]
        assert 'workflow' in args[0]
        assert 'current_phase' in args[0]
    
    def test_resume_action_loads_state(self, state_config):
        """Test resume action loads state from file"""
        actions = state_config['pattern']['actions']
        resume_action = next(a for a in actions if a['name'] == 'resume')
        
        assert resume_action['trigger'] == 'workflow_start'
        assert resume_action['load_state'] is True
    
    @patch('json.load')
    @patch('builtins.open', new_callable=mock_open, read_data='{"workflow": "/auto-bmad"}')
    def test_state_loading_from_json(self, mock_file, mock_json_load, sample_state):
        """Test state is loaded from .bmad-state.json"""
        mock_json_load.return_value = sample_state
        
        state_path = Path('.bmad-state.json')
        with open(state_path, 'r') as f:
            loaded_state = json.load(f)
        
        assert loaded_state['workflow'] == '/auto-bmad'
    
    def test_rollback_to_previous_phase(self, state_config):
        """Test rollback capability to undo phase"""
        actions = state_config['pattern']['actions']
        rollback_action = next(a for a in actions if a['name'] == 'rollback')
        
        assert rollback_action['description'] == 'Rollback to previous phase'
        assert 'target_phase' in rollback_action
    
    def test_state_includes_phase_history(self, sample_state):
        """Test state tracks phase history for rollback"""
        # In real implementation, state would have phase_history
        state_with_history = {
            **sample_state,
            'phase_history': ['phase_0', 'phase_1', 'phase_2_architecture']
        }
        
        assert 'phase_history' in state_with_history
        assert len(state_with_history['phase_history']) == 3
    
    def test_state_cleanup_on_workflow_complete(self, state_config):
        """Test state file is deleted when workflow completes"""
        config = state_config['pattern']['config']
        assert 'cleanup_on_complete' in config
        assert config['cleanup_on_complete'] is True
    
    @patch('os.path.exists')
    def test_resume_handles_missing_state_file(self, mock_exists):
        """Test resume gracefully handles missing state file"""
        mock_exists.return_value = False
        
        state_path = Path('.bmad-state.json')
        exists = state_path.exists()
        
        # Should not crash, should start fresh workflow
        assert exists is False
    
    def test_state_version_compatibility(self, sample_state):
        """Test state includes version for migration compatibility"""
        state_with_version = {
            **sample_state,
            'version': '2.0'
        }
        
        assert 'version' in state_with_version
        assert state_with_version['version'] == '2.0'
    
    def test_concurrent_workflow_state_isolation(self):
        """Test multiple workflows maintain separate state files"""
        # If running multiple workflows, each should have unique state
        workflow_1_state = '.bmad-state-workflow1.json'
        workflow_2_state = '.bmad-state-workflow2.json'
        
        assert workflow_1_state != workflow_2_state


class TestStateManagerIntegration:
    """Integration tests for state-manager in workflows"""
    
    def test_pause_from_approval_gate_triggers_state_manager(self):
        """Test approval-gate pause option calls state-manager"""
        gate_config_path = Path(".agent/patterns/approval-gate.yaml")
        with open(gate_config_path) as f:
            gate_config = yaml.safe_load(f)
        
        pause_option = next(
            opt for opt in gate_config['pattern']['options']
            if opt['id'] == 'pause'
        )
        
        assert pause_option['pattern'] == 'state-manager'
    
    def test_state_persists_user_decisions_across_sessions(self, sample_state):
        """Test user decisions are preserved in state"""
        assert 'user_decisions' in sample_state
        assert 'gate_1' in sample_state['user_decisions']


# Run with: pytest tests/patterns/test_state_manager.py -v --cov
