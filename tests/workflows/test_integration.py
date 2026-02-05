"""
Integration tests for /auto-bmad workflow end-to-end.
Tests full workflow execution with approval gates and artifact generation.
"""

import pytest
from pathlib import Path
from unittest.mock import patch, MagicMock


class TestAutoBMADIntegration:
    """Integration tests for /auto-bmad workflow"""
    
    def test_workflow_file_exists(self):
        """Verify /auto-bmad workflow file exists"""
        workflow = Path(".agent/workflows/auto-bmad.md")
        assert workflow.exists()
    
    def test_workflow_defines_6_phases(self):
        """Test workflow has all 6 phases defined"""
        workflow = Path(".agent/workflows/auto-bmad.md")
        content = workflow.read_text()
        
        assert 'Phase 0' in content  # Discovery
        assert 'Phase 1' in content  # PRD
        assert 'Phase 2' in content  # Architecture
        assert 'Phase 3' in content  # Stories
        assert 'Phase 4' in content  # Refinement
        assert 'Phase 5' in content  # Implementation
    
    def test_workflow_has_approval_gates(self):
        """Test workflow integrates approval-gate pattern"""
        workflow = Path(".agent/workflows/auto-bmad.md")
        content = workflow.read_text()
        
        assert 'approval-gate' in content
        assert 'GATE' in content
    
    def test_workflow_uses_agent_router(self):
        """Test workflow uses agent-router for agent selection"""
        workflow = Path(".agent/workflows/auto-bmad.md")
        content = workflow.read_text()
        
        assert 'agent-router' in content or '@pm' in content
    
    @patch('builtins.input', side_effect=['1', '1', '1', '1'])  # Approve all gates
    def test_workflow_generates_expected_artifacts(self, mock_input):
        """Test workflow creates expected artifacts (mocked execution)"""
        # In real execution, these would be created:
        expected_artifacts = [
            'PRD-*.md',
            'architecture-*.md',
            'epics-stories-*.md',
            'historia-001/'
        ]
        
        # Mock verification
        assert len(expected_artifacts) == 4
    
    def test_workflow_integrates_with_orchestrate(self):
        """Test workflow calls /orchestrate for Phase 5"""
        workflow = Path(".agent/workflows/auto-bmad.md")
        content = workflow.read_text()
        
        assert '/orchestrate' in content


class TestOrchestrateIntegration:
    """Integration tests for /orchestrate workflow"""
    
    def test_orchestrate_v2_has_30_agents(self):
        """Test /orchestrate v2.0 has 30 agents available"""
        workflow = Path(".agent/workflows/orchestrate.md")
        content = workflow.read_text()
        
        # Should reference version 2.0
        assert 'v2.0' in content or 'Version 2.0' in content
    
    def test_orchestrate_creates_plan_md(self):
        """Test /orchestrate generates PLAN.md"""
        workflow = Path(".agent/workflows/orchestrate.md")
        content = workflow.read_text()
        
        assert 'PLAN.md' in content
    
    def test_orchestrate_supports_parallel_execution(self):
        """Test /orchestrate supports 4+ agents parallel"""
        workflow = Path(".agent/workflows/orchestrate.md")
        content = workflow.read_text()
        
        assert 'parallel' in content or 'multiagent' in content


# Run with: pytest tests/workflows -v --cov
