"""Admin settings endpoints: which filters end users see in view mode."""
from fastapi import APIRouter

from ..models import FilterSettings
from ..services import settings as settings_service

router = APIRouter(prefix="/settings", tags=["settings"])


@router.get("/filters", response_model=FilterSettings)
def read_filters() -> FilterSettings:
    return settings_service.get_filters()


@router.put("/filters", response_model=FilterSettings)
def update_filters(payload: FilterSettings) -> FilterSettings:
    return settings_service.set_filters(payload)
