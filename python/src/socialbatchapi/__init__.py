"""Python client for SocialBatchAPI.

Batch public posts, creator profiles, comments, keyword search results, and optional
video transcripts across 16 global and Chinese social media platforms through one REST API.
Use pricing() for current platform rates and quote() for a free batch estimate.
Failed items in an accepted batch cost 0 credits.

    from socialbatchapi import SocialBatchAPI

    sb = SocialBatchAPI()  # reads SOCIALBATCH_API_KEY
    result = sb.posts(["https://www.tiktok.com/@creator/video/742891034819201"])
    print(result["batch"]["charged_credits"])

Docs: https://socialbatchapi.com/docs
"""
from .client import DEFAULT_BASE_URL, PLATFORMS, Platform, SocialBatchAPI, SocialBatchAPIError

__all__ = [
    "SocialBatchAPI",
    "SocialBatchAPIError",
    "DEFAULT_BASE_URL",
    "PLATFORMS",
    "Platform",
    "__version__",
]
__version__ = "0.2.1"
