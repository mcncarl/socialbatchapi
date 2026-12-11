"""Python client for SocialBatchAPI.

Batch public posts, creator profiles, comments, keyword search results, and optional
video transcripts across 16 global and Chinese social media platforms through one REST API.
Prepaid credit billing ($1 = 10,000 credits, 1 credit = $0.0001; from 3 credits per post;
failed items in an accepted batch cost 0 credits).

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
__version__ = "0.2.0"
