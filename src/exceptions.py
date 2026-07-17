"""Custom exceptions for IDA Toolkit."""


class DownloadError(Exception):
    """Raised when downloading fails."""


class TranslateError(Exception):
    """Raised when subtitle translation fails."""


class ArchiveError(Exception):
    """Raised when archive creation fails."""
