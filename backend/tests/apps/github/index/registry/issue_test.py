"""Tests for GitHub issue index."""

from unittest.mock import MagicMock, patch

from apps.github.index.registry.issue import IssueIndex
from apps.github.models.issue import Issue


class TestIssueIndex:
    """Test cases for IssueIndex."""

    def test_fields_include_assignees_count(self):
        """Test that idx_assignees_count is indexed for issue sorting."""
        assert "idx_assignees_count" in IssueIndex.fields

    def test_idx_assignees_count_returns_assignee_total(self):
        """Test that idx_assignees_count counts prefetched assignees."""
        issue = Issue()
        mock_assignees = MagicMock()
        mock_assignees.all.return_value = [MagicMock(), MagicMock()]
        with patch.object(Issue, "assignees", new=mock_assignees):
            assert issue.idx_assignees_count == 2

    @patch("apps.github.index.registry.issue.IndexBase.configure_replicas")
    def test_configure_replicas(self, mock_configure_replicas):
        """Test that issue sorting replicas are registered for all sort options."""
        IssueIndex.configure_replicas()
        mock_configure_replicas.assert_called_once_with(
            "issues",
            {
                "assignees_count_asc": ["asc(idx_assignees_count)"],
                "assignees_count_desc": ["desc(idx_assignees_count)"],
                "comments_count_asc": ["asc(idx_comments_count)"],
                "comments_count_desc": ["desc(idx_comments_count)"],
                "created_at_asc": ["asc(idx_created_at)"],
                "created_at_desc": ["desc(idx_created_at)"],
                "repository_stars_count_asc": ["asc(idx_repository_stars_count)"],
                "repository_stars_count_desc": ["desc(idx_repository_stars_count)"],
            },
        )
