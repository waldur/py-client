import datetime
from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.proposal_administrative_check_result_status_enum import ProposalAdministrativeCheckResultStatusEnum

if TYPE_CHECKING:
    from ..models.proposal_administrative_check_result_data import ProposalAdministrativeCheckResultData


T = TypeVar("T", bound="ProposalAdministrativeCheckResult")


@_attrs_define
class ProposalAdministrativeCheckResult:
    """
    Attributes:
        check_key (str): Key of the check in the registry.
        name (str): Name of the check; its key when no longer registered.
        status (ProposalAdministrativeCheckResultStatusEnum):
        detail (str):
        data (ProposalAdministrativeCheckResultData): What the result was worked out from, e.g. per team member.
        checked_at (datetime.datetime):
    """

    check_key: str
    name: str
    status: ProposalAdministrativeCheckResultStatusEnum
    detail: str
    data: "ProposalAdministrativeCheckResultData"
    checked_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        check_key = self.check_key

        name = self.name

        status = self.status.value

        detail = self.detail

        data = self.data.to_dict()

        checked_at = self.checked_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "check_key": check_key,
                "name": name,
                "status": status,
                "detail": detail,
                "data": data,
                "checked_at": checked_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.proposal_administrative_check_result_data import ProposalAdministrativeCheckResultData

        d = dict(src_dict)
        check_key = d.pop("check_key")

        name = d.pop("name")

        status = ProposalAdministrativeCheckResultStatusEnum(d.pop("status"))

        detail = d.pop("detail")

        data = ProposalAdministrativeCheckResultData.from_dict(d.pop("data"))

        checked_at = isoparse(d.pop("checked_at"))

        proposal_administrative_check_result = cls(
            check_key=check_key,
            name=name,
            status=status,
            detail=detail,
            data=data,
            checked_at=checked_at,
        )

        proposal_administrative_check_result.additional_properties = d
        return proposal_administrative_check_result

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
