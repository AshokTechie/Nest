"""GitHub issue index."""

from apps.common.index import IndexBase, register
from apps.github.models.issue import Issue


@register(Issue)
class IssueIndex(IndexBase):
    """Issue index."""

    index_name = "issues"

    fields = (
        "idx_assignees_count",
        "idx_author_login",
        "idx_author_name",
        "idx_comments_count",
        "idx_created_at",
        "idx_hint",
        "idx_labels",
        "idx_project_description",
        "idx_project_level",
        "idx_project_name",
        "idx_project_tags",
        "idx_project_url",
        "idx_repository_contributors_count",
        "idx_repository_description",
        "idx_repository_forks_count",
        "idx_repository_languages",
        "idx_repository_name",
        "idx_repository_stars_count",
        "idx_repository_topics",
        "idx_summary",
        "idx_title",
        "idx_updated_at",
        "idx_url",
    )

    settings = {
        "attributesForFaceting": [
            "idx_title",
            "idx_project_name",
            "idx_repository_name",
            "idx_project_tags",
            "idx_repository_topics",
        ],
        "attributeForDistinct": "idx_project_name",
        "minProximity": 4,
        "indexLanguages": ["en"],
        "customRanking": [
            "desc(idx_created_at)",
            "desc(idx_updated_at)",
            "desc(idx_comments_count)",
            "desc(idx_repository_contributors_count)",
            "desc(idx_repository_stars_count)",
            "desc(idx_repository_forks_count)",
        ],
        "ranking": [
            "typo",
            "words",
            "filters",
            "proximity",
            "attribute",
            "exact",
            "custom",
        ],
        "searchableAttributes": [
            "unordered(idx_title, idx_project_name, idx_repository_name)",
            "unordered(idx_labels, idx_repository_languages)",
            "unordered(idx_project_description, idx_repository_description)",
            "unordered(idx_project_tags, idx_repository_topics)",
            "unordered(idx_author_login, idx_author_name)",
            "unordered(idx_summary)",
            "unordered(idx_project_level)",
        ],
    }

    should_index = "is_indexable"

    @staticmethod
    def configure_replicas() -> None:  # type: ignore[override]
        """Configure the settings for issue replicas."""
        replicas = {
            "assignees_count_asc": ["asc(idx_assignees_count)"],
            "assignees_count_desc": ["desc(idx_assignees_count)"],
            "comments_count_asc": ["asc(idx_comments_count)"],
            "comments_count_desc": ["desc(idx_comments_count)"],
            "created_at_asc": ["asc(idx_created_at)"],
            "created_at_desc": ["desc(idx_created_at)"],
            "repository_stars_count_asc": ["asc(idx_repository_stars_count)"],
            "repository_stars_count_desc": ["desc(idx_repository_stars_count)"],
        }

        IndexBase.configure_replicas("issues", replicas)

    @staticmethod
    def update_synonyms():
        """Update synonyms for the issue index.

        Returns
            None

        """
        return IndexBase.reindex_synonyms("github", "issues")

    def get_entities(self):
        """Get entities for indexing.

        Returns
            QuerySet: A queryset of Issue objects to be indexed.

        """
        return Issue.open_issues.assignable.select_related(
            "repository",
        ).prefetch_related(
            "assignees",
            "labels",
            "repository__project_set",
        )
