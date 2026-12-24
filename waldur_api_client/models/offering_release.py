import datetime
from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.offering_release_status_enum import OfferingReleaseStatusEnum
from ..models.release_stability_enum import ReleaseStabilityEnum
from ..types import UNSET, Unset

T = TypeVar("T", bound="OfferingRelease")


@_attrs_define
class OfferingRelease:
    """
    Attributes:
        url (str):
        uuid (UUID):
        offering (str):
        offering_uuid (UUID):
        version (str): SemVer 2.0.0 version, such as 1.2.0 or v1.2.0-rc.1.
        stability (ReleaseStabilityEnum):
        created (datetime.datetime):
        modified (datetime.datetime):
        status (Union[Unset, OfferingReleaseStatusEnum]):
        released_at (Union[None, Unset, datetime.datetime]):
        changelog (Union[Unset, str]): What the release brings, in markdown.
        min_upgrade_from (Union[Unset, str]): The earliest version a resource may move to this release from. Any when
            empty.
    """

    url: str
    uuid: UUID
    offering: str
    offering_uuid: UUID
    version: str
    stability: ReleaseStabilityEnum
    created: datetime.datetime
    modified: datetime.datetime
    status: Union[Unset, OfferingReleaseStatusEnum] = UNSET
    released_at: Union[None, Unset, datetime.datetime] = UNSET
    changelog: Union[Unset, str] = UNSET
    min_upgrade_from: Union[Unset, str] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        url = self.url

        uuid = str(self.uuid)

        offering = self.offering

        offering_uuid = str(self.offering_uuid)

        version = self.version

        stability = self.stability.value

        created = self.created.isoformat()

        modified = self.modified.isoformat()

        status: Union[Unset, str] = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        released_at: Union[None, Unset, str]
        if isinstance(self.released_at, Unset):
            released_at = UNSET
        elif isinstance(self.released_at, datetime.datetime):
            released_at = self.released_at.isoformat()
        else:
            released_at = self.released_at

        changelog = self.changelog

        min_upgrade_from = self.min_upgrade_from

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "url": url,
                "uuid": uuid,
                "offering": offering,
                "offering_uuid": offering_uuid,
                "version": version,
                "stability": stability,
                "created": created,
                "modified": modified,
            }
        )
        if status is not UNSET:
            field_dict["status"] = status
        if released_at is not UNSET:
            field_dict["released_at"] = released_at
        if changelog is not UNSET:
            field_dict["changelog"] = changelog
        if min_upgrade_from is not UNSET:
            field_dict["min_upgrade_from"] = min_upgrade_from

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        url = d.pop("url")

        uuid = UUID(d.pop("uuid"))

        offering = d.pop("offering")

        offering_uuid = UUID(d.pop("offering_uuid"))

        version = d.pop("version")

        stability = ReleaseStabilityEnum(d.pop("stability"))

        created = isoparse(d.pop("created"))

        modified = isoparse(d.pop("modified"))

        _status = d.pop("status", UNSET)
        status: Union[Unset, OfferingReleaseStatusEnum]
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = OfferingReleaseStatusEnum(_status)

        def _parse_released_at(data: object) -> Union[None, Unset, datetime.datetime]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                released_at_type_0 = isoparse(data)

                return released_at_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, Unset, datetime.datetime], data)

        released_at = _parse_released_at(d.pop("released_at", UNSET))

        changelog = d.pop("changelog", UNSET)

        min_upgrade_from = d.pop("min_upgrade_from", UNSET)

        offering_release = cls(
            url=url,
            uuid=uuid,
            offering=offering,
            offering_uuid=offering_uuid,
            version=version,
            stability=stability,
            created=created,
            modified=modified,
            status=status,
            released_at=released_at,
            changelog=changelog,
            min_upgrade_from=min_upgrade_from,
        )

        offering_release.additional_properties = d
        return offering_release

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
