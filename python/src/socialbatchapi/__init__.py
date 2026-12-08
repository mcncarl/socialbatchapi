"""Python client for SocialBatchAPI (Social Batch API).

Public posts, creator profiles, comments and keyword search results from global and
Chinese social platforms through one REST API. Pay as you go in USD from $0.005 per item;
failed items cost $0.00.

    from socialbatchapi import SocialBatchAPI

    sb = SocialBatchAPI()  # reads SOCIALBATCH_API_KEY
    result = sb.posts(["https://www.tiktok.com/@creator/video/742891034819201"])

Docs: https://socialbatchapi.com/docs
"""
from .client import DEFAULT_BASE_URL, SocialBatchAPI, SocialBatchAPIError

__all__ = ["SocialBatchAPI", "SocialBatchAPIError", "DEFAULT_BASE_URL", "__version__"]
__version__ = "0.1.0"
