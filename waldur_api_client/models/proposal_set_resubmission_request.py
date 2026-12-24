from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="ProposalSetResubmissionRequest")


@_attrs_define
class ProposalSetResubmissionRequest:
    """
    Attributes:
        resubmission_of (Union[None, UUID]): The earlier proposal, one of resubmission_candidates; null when the
            proposal resubmits none.
    """

    resubmission_of: Union[None, UUID]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        resubmission_of: Union[None, str]
        if isinstance(self.resubmission_of, UUID):
            resubmission_of = str(self.resubmission_of)
        else:
            resubmission_of = self.resubmission_of

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "resubmission_of": resubmission_of,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_resubmission_of(data: object) -> Union[None, UUID]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                resubmission_of_type_0 = UUID(data)

                return resubmission_of_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, UUID], data)

        resubmission_of = _parse_resubmission_of(d.pop("resubmission_of"))

        proposal_set_resubmission_request = cls(
            resubmission_of=resubmission_of,
        )

        proposal_set_resubmission_request.additional_properties = d
        return proposal_set_resubmission_request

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
