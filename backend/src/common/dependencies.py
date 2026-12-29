"""Common dependencies for FastAPI endpoints."""

from typing import Optional
from fastapi import HTTPException, status, Request


def get_current_request_id(request: Request) -> Optional[str]:
    """Get the current request ID from request state."""
    return getattr(request.state, "request_id", None)


def get_pagination_params(
    page: int = 1,
    page_size: int = 20,
    max_page_size: int = 100
) -> dict:
    """Get pagination parameters with validation."""
    if page < 1:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Page number must be greater than 0"
        )
    
    if page_size < 1:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Page size must be greater than 0"
        )
    
    if page_size > max_page_size:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Page size cannot exceed {max_page_size}"
        )
    
    return {
        "page": page,
        "page_size": page_size,
        "offset": (page - 1) * page_size
    }


# Authentication dependencies live in src.auth.dependencies
# Re-exported here for backward compatibility
from src.auth.dependencies import get_current_user_optional as get_optional_current_user
from src.auth.dependencies import get_current_user