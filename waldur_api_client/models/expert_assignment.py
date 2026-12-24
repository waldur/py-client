from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.expert_assignment_kind_enum import ExpertAssignmentKindEnum

T = TypeVar("T", bound="ExpertAssignment")


@_attrs_define
class ExpertAssignment:
    """
    Attributes:
        kind (ExpertAssignmentKindEnum):
        name (str):
        proposal_uuid (Union[None, str]):
        proposal_name (Union[None, str]):
    """

    kind: ExpertAssignmentKindEnum
    name: str
    proposal_uuid: Union[None, str]
    proposal_name: Union[None, str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind.value

        name = self.name

        proposal_uuid: Union[None, str]
        proposal_uuid = self.proposal_uuid

        proposal_name: Union[None, str]
        proposal_name = self.proposal_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "kind": kind,
                "name": name,
                "proposal_uuid": proposal_uuid,
                "proposal_name": proposal_name,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        kind = ExpertAssignmentKindEnum(d.pop("kind"))

        name = d.pop("name")

        def _parse_proposal_uuid(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        proposal_uuid = _parse_proposal_uuid(d.pop("proposal_uuid"))

        def _parse_proposal_name(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        proposal_name = _parse_proposal_name(d.pop("proposal_name"))

        expert_assignment = cls(
            kind=kind,
            name=name,
            proposal_uuid=proposal_uuid,
            proposal_name=proposal_name,
        )

        expert_assignment.additional_properties = d
        return expert_assignment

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
