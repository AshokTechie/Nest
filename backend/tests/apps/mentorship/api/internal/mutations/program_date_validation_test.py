"""Tests for clamping mentorship module dates when program dates change."""

from datetime import UTC, datetime
from unittest.mock import MagicMock

from apps.mentorship.api.internal.mutations.program import clamp_module_dates_to_program


def _make_module(started_at: datetime, ended_at: datetime) -> MagicMock:
    module = MagicMock()
    module.started_at = started_at
    module.ended_at = ended_at
    return module


def _make_program(started_at: datetime, ended_at: datetime, modules: list[MagicMock]) -> MagicMock:
    program = MagicMock()
    program.key = "test-program"
    program.started_at = started_at
    program.ended_at = ended_at
    program.modules.all.return_value = modules
    return program


class TestClampModuleDatesToProgram:
    """Test cases for clamp_module_dates_to_program."""

    def test_clamps_module_start_and_end_within_program_range(self):
        """Test that out-of-range start and end dates are clamped to program bounds."""
        prog_start = datetime(2026, 6, 1, tzinfo=UTC)
        prog_end = datetime(2026, 8, 31, tzinfo=UTC)
        module = _make_module(
            datetime(2026, 5, 1, tzinfo=UTC),
            datetime(2026, 9, 15, tzinfo=UTC),
        )
        program = _make_program(prog_start, prog_end, [module])

        count = clamp_module_dates_to_program(program)

        assert count == 1
        assert module.started_at == prog_start
        assert module.ended_at == prog_end
        module.save.assert_called_once_with(update_fields=["started_at", "ended_at"])

    def test_leaves_in_range_module_untouched(self):
        """Test that modules already inside the program range are not saved."""
        prog_start = datetime(2026, 6, 1, tzinfo=UTC)
        prog_end = datetime(2026, 8, 31, tzinfo=UTC)
        mod_start = datetime(2026, 6, 10, tzinfo=UTC)
        mod_end = datetime(2026, 7, 20, tzinfo=UTC)
        module = _make_module(mod_start, mod_end)
        program = _make_program(prog_start, prog_end, [module])

        count = clamp_module_dates_to_program(program)

        assert count == 0
        assert module.started_at == mod_start
        assert module.ended_at == mod_end
        module.save.assert_not_called()

    def test_clamps_module_entirely_before_program_start(self):
        """Test that a module ending before the new program start stays non-inverted."""
        prog_start = datetime(2026, 6, 1, tzinfo=UTC)
        prog_end = datetime(2026, 8, 31, tzinfo=UTC)
        module = _make_module(
            datetime(2026, 4, 1, tzinfo=UTC),
            datetime(2026, 5, 1, tzinfo=UTC),
        )
        program = _make_program(prog_start, prog_end, [module])

        count = clamp_module_dates_to_program(program)

        assert count == 1
        assert module.started_at == prog_start
        assert module.ended_at == prog_start
        module.save.assert_called_once_with(update_fields=["started_at", "ended_at"])

    def test_clamps_module_entirely_after_program_end(self):
        """Test that a module starting after the new program end stays non-inverted."""
        prog_start = datetime(2026, 6, 1, tzinfo=UTC)
        prog_end = datetime(2026, 8, 31, tzinfo=UTC)
        module = _make_module(
            datetime(2026, 9, 10, tzinfo=UTC),
            datetime(2026, 10, 1, tzinfo=UTC),
        )
        program = _make_program(prog_start, prog_end, [module])

        count = clamp_module_dates_to_program(program)

        assert count == 1
        assert module.started_at == prog_end
        assert module.ended_at == prog_end
        module.save.assert_called_once_with(update_fields=["ended_at", "started_at"])
