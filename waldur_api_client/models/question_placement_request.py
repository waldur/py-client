from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="QuestionPlacementRequest")


@_attrs_define
class QuestionPlacementRequest:
    """
    Attributes:
        uuid (UUID): A top-level question of the form.
        section (Union[None, UUID, Unset]): The section to show it under, or null for none.
    """

    uuid: UUID
    section: Union[None, UUID, Unset] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        uuid = str(self.uuid)

        section: Union[None, Unset, str]
        if isinstance(self.section, Unset):
            section = UNSET
        elif isinstance(self.section, UUID):
            section = str(self.section)
        else:
            section = self.section

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "uuid": uuid,
            }
        )
        if section is not UNSET:
            field_dict["section"] = section

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        uuid = UUID(d.pop("uuid"))

        def _parse_section(data: object) -> Union[None, UUID, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                section_type_0 = UUID(data)

                return section_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, UUID, Unset], data)

        section = _parse_section(d.pop("section", UNSET))

        question_placement_request = cls(
            uuid=uuid,
            section=section,
        )

        question_placement_request.additional_properties = d
        return question_placement_request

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
