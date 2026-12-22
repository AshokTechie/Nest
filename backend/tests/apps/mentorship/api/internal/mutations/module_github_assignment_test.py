"""Tests for GitHub issue assignment syncing in mentorship modules."""

from unittest.mock import MagicMock, patch

import pytest
from django.core.exceptions import ValidationError
from github.GithubException import GithubException

from apps.mentorship.api.internal.mutations.module import (
    ISSUE_REPO_MISMATCH_MSG,
    _validate_issue_belongs_to_module_project,
    assign_user_on_github,
)


def _make_linked_issue(org_login="OWASP", repo_name="Nest", number=42):
    issue = MagicMock()
    issue.id = 1
    issue.number = number
    issue.repository.name = repo_name
    issue.repository.organization.login = org_login
    return issue


class TestAssignUserOnGithub:
    """Test cases for assign_user_on_github."""

    @patch("apps.mentorship.api.internal.mutations.module.get_github_client")
    def test_assigns_user_successfully(self, mock_get_client):
        """Test that add_to_assignees is called with the user login."""
        issue = _make_linked_issue()
        gh_issue = mock_get_client.return_value.get_repo.return_value.get_issue.return_value

        success, error = assign_user_on_github(issue, "octocat")

        assert success is True
        assert error is None
        mock_get_client.return_value.get_repo.assert_called_once_with("OWASP/Nest")
        mock_get_client.return_value.get_repo.return_value.get_issue.assert_called_once_with(42)
        gh_issue.add_to_assignees.assert_called_once_with("octocat")

    @patch("apps.mentorship.api.internal.mutations.module.get_github_client")
    def test_handles_github_exception_gracefully(self, mock_get_client):
        """Test that GitHub API errors return failure without raising."""
        issue = _make_linked_issue()
        gh_issue = mock_get_client.return_value.get_repo.return_value.get_issue.return_value
        gh_issue.add_to_assignees.side_effect = GithubException(
            422, {"message": "Validation Failed"}, None
        )

        success, error = assign_user_on_github(issue, "invalid-user")

        assert success is False
        assert error is not None

    @patch("apps.mentorship.api.internal.mutations.module.get_github_client")
    def test_handles_missing_credentials_gracefully(self, mock_get_client):
        """Test that missing GitHub credentials return failure without raising."""
        issue = _make_linked_issue()
        mock_get_client.side_effect = ValueError("GitHub App configuration is incomplete.")

        success, error = assign_user_on_github(issue, "octocat")

        assert success is False
        assert "incomplete" in error

    @patch("apps.mentorship.api.internal.mutations.module.get_github_client")
    def test_handles_network_error_gracefully(self, mock_get_client):
        """Test that network errors return failure without raising."""
        issue = _make_linked_issue()
        mock_get_client.return_value.get_repo.side_effect = OSError("network unreachable")

        success, error = assign_user_on_github(issue, "octocat")

        assert success is False
        assert "network unreachable" in error

    def test_returns_false_when_issue_missing_github_metadata(self):
        """Test that issues without repository or number are skipped safely."""
        issue = MagicMock()
        issue.id = 9
        issue.repository = None
        issue.number = None

        success, error = assign_user_on_github(issue, "octocat")

        assert success is False
        assert error is not None


class TestValidateIssueBelongsToModuleProject:
    """Test cases for _validate_issue_belongs_to_module_project."""

    def test_passes_when_repository_belongs_to_project(self):
        """Test that matching repository and project passes validation."""
        module = MagicMock()
        module.project_id = 10
        module.project.repositories.filter.return_value.exists.return_value = True
        issue = MagicMock()
        issue.repository_id = 20

        _validate_issue_belongs_to_module_project(module, issue)

        module.project.repositories.filter.assert_called_once_with(pk=20)

    def test_raises_when_repository_does_not_belong_to_project(self):
        """Test that mismatched repository raises ValidationError."""
        module = MagicMock()
        module.project_id = 10
        module.project.repositories.filter.return_value.exists.return_value = False
        issue = MagicMock()
        issue.repository_id = 99

        with pytest.raises(ValidationError, match=ISSUE_REPO_MISMATCH_MSG):
            _validate_issue_belongs_to_module_project(module, issue)

    def test_raises_when_module_or_issue_missing_fk(self):
        """Test that missing project or repository raises ValidationError."""
        module = MagicMock()
        module.project_id = None
        issue = MagicMock()
        issue.repository_id = 20

        with pytest.raises(ValidationError, match=ISSUE_REPO_MISMATCH_MSG):
            _validate_issue_belongs_to_module_project(module, issue)
