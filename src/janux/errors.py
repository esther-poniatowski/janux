"""
janux.errors
=============

Exception hierarchy for the Janux package.

All Janux-specific exceptions inherit from :class:`JanuxError`, enabling
callers to catch ``JanuxError`` for broad handling or individual subtypes
for fine-grained control.
"""


class JanuxError(Exception):
    """Base exception for all Janux errors."""


# The public name shadows the built-in exception inside this module only.
class ConnectionError(JanuxError):  # pylint: disable=redefined-builtin
    """Raised when an SSH connection cannot be established."""


class ConfigurationError(JanuxError):
    """Raised when configuration is invalid or missing."""


class AuthenticationError(JanuxError):
    """Raised when authentication with a remote host fails."""
