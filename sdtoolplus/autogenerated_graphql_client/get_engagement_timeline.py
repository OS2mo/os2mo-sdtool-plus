from datetime import datetime
from typing import List
from typing import Optional
from uuid import UUID

from pydantic import Field

from .base_model import BaseModel


class GetEngagementTimeline(BaseModel):
    engagements: "GetEngagementTimelineEngagements"


class GetEngagementTimelineEngagements(BaseModel):
    objects: List["GetEngagementTimelineEngagementsObjects"]


class GetEngagementTimelineEngagementsObjects(BaseModel):
    uuid: UUID
    validities: List["GetEngagementTimelineEngagementsObjectsValidities"]


class GetEngagementTimelineEngagementsObjectsValidities(BaseModel):
    user_key: str
    primary_uuid: Optional[UUID]
    validity: "GetEngagementTimelineEngagementsObjectsValiditiesValidity"
    extension_1: Optional[str]
    extension_2: Optional[str]
    extension_3: Optional[str]
    extension_4: Optional[str]
    extension_5: Optional[str]
    extension_6: Optional[str]
    extension_7: Optional[str]
    extension_8: Optional[str]
    extension_9: Optional[str]
    extension_10: Optional[str]
    employee_uuid: UUID
    org_unit_uuid: UUID
    engagement_type_uuid: UUID
    job_function_uuid: UUID
    fraction: Optional[int]
    explicit_manager: Optional[
        "GetEngagementTimelineEngagementsObjectsValiditiesExplicitManager"
    ]
    title: Optional["GetEngagementTimelineEngagementsObjectsValiditiesTitle"]


class GetEngagementTimelineEngagementsObjectsValiditiesValidity(BaseModel):
    from_: datetime = Field(alias="from")
    to: Optional[datetime]


class GetEngagementTimelineEngagementsObjectsValiditiesExplicitManager(BaseModel):
    uuid: UUID


class GetEngagementTimelineEngagementsObjectsValiditiesTitle(BaseModel):
    uuid: UUID


GetEngagementTimeline.update_forward_refs()
GetEngagementTimelineEngagements.update_forward_refs()
GetEngagementTimelineEngagementsObjects.update_forward_refs()
GetEngagementTimelineEngagementsObjectsValidities.update_forward_refs()
GetEngagementTimelineEngagementsObjectsValiditiesValidity.update_forward_refs()
GetEngagementTimelineEngagementsObjectsValiditiesExplicitManager.update_forward_refs()
GetEngagementTimelineEngagementsObjectsValiditiesTitle.update_forward_refs()
