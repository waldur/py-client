import datetime
from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.dr_protection_status_enum import DRProtectionStatusEnum

T = TypeVar("T", bound="DRProtectionStatus")


@_attrs_define
class DRProtectionStatus:
    """
    Attributes:
        status (DRProtectionStatusEnum):
        last_backup_at (Union[None, datetime.datetime]):
        rpo_breached_since (Union[None, datetime.datetime]):
    """

    status: DRProtectionStatusEnum
    last_backup_at: Union[None, datetime.datetime]
    rpo_breached_since: Union[None, datetime.datetime]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        status = self.status.value

        last_backup_at: Union[None, str]
        if isinstance(self.last_backup_at, datetime.datetime):
            last_backup_at = self.last_backup_at.isoformat()
        else:
            last_backup_at = self.last_backup_at

        rpo_breached_since: Union[None, str]
        if isinstance(self.rpo_breached_since, datetime.datetime):
            rpo_breached_since = self.rpo_breached_since.isoformat()
        else:
            rpo_breached_since = self.rpo_breached_since

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "status": status,
                "last_backup_at": last_backup_at,
                "rpo_breached_since": rpo_breached_since,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        status = DRProtectionStatusEnum(d.pop("status"))

        def _parse_last_backup_at(data: object) -> Union[None, datetime.datetime]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_backup_at_type_0 = isoparse(data)

                return last_backup_at_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, datetime.datetime], data)

        last_backup_at = _parse_last_backup_at(d.pop("last_backup_at"))

        def _parse_rpo_breached_since(data: object) -> Union[None, datetime.datetime]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                rpo_breached_since_type_0 = isoparse(data)

                return rpo_breached_since_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, datetime.datetime], data)

        rpo_breached_since = _parse_rpo_breached_since(d.pop("rpo_breached_since"))

        dr_protection_status = cls(
            status=status,
            last_backup_at=last_backup_at,
            rpo_breached_since=rpo_breached_since,
        )

        dr_protection_status.additional_properties = d
        return dr_protection_status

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
