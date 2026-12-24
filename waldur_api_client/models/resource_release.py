import datetime
from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.offering_release_status_enum import OfferingReleaseStatusEnum
from ..models.release_stability_enum import ReleaseStabilityEnum

T = TypeVar("T", bound="ResourceRelease")


@_attrs_define
class ResourceRelease:
    """
    Attributes:
        version (str):
        released_at (Union[None, datetime.datetime]):
        changelog (str): Markdown.
        uuid (UUID):
        status (OfferingReleaseStatusEnum):
        stability (ReleaseStabilityEnum):
    """

    version: str
    released_at: Union[None, datetime.datetime]
    changelog: str
    uuid: UUID
    status: OfferingReleaseStatusEnum
    stability: ReleaseStabilityEnum
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        version = self.version

        released_at: Union[None, str]
        if isinstance(self.released_at, datetime.datetime):
            released_at = self.released_at.isoformat()
        else:
            released_at = self.released_at

        changelog = self.changelog

        uuid = str(self.uuid)

        status = self.status.value

        stability = self.stability.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "version": version,
                "released_at": released_at,
                "changelog": changelog,
                "uuid": uuid,
                "status": status,
                "stability": stability,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        version = d.pop("version")

        def _parse_released_at(data: object) -> Union[None, datetime.datetime]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                released_at_type_0 = isoparse(data)

                return released_at_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, datetime.datetime], data)

        released_at = _parse_released_at(d.pop("released_at"))

        changelog = d.pop("changelog")

        uuid = UUID(d.pop("uuid"))

        status = OfferingReleaseStatusEnum(d.pop("status"))

        stability = ReleaseStabilityEnum(d.pop("stability"))

        resource_release = cls(
            version=version,
            released_at=released_at,
            changelog=changelog,
            uuid=uuid,
            status=status,
            stability=stability,
        )

        resource_release.additional_properties = d
        return resource_release

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
