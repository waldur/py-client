from collections.abc import Mapping
from typing import Any, TypeVar, Union
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.start_application_form_source_enum import StartApplicationFormSourceEnum
from ..types import UNSET, Unset

T = TypeVar("T", bound="StartApplicationFormRequest")


@_attrs_define
class StartApplicationFormRequest:
    """
    Attributes:
        source (StartApplicationFormSourceEnum):
        name (str):
        checklist (Union[Unset, UUID]): The template, with source=template: a form the portal shares or one of the
            call's organization, which no other call owns. The call's current form is accepted too.
        call (Union[Unset, UUID]): The call whose application form is copied, with source=call: one the user may update.
        replace (Union[Unset, bool]): Confirms replacing the form the call uses now. The replaced form is deleted when
            it was the call's own and nothing else uses it, and only detached otherwise. Default: False.
    """

    source: StartApplicationFormSourceEnum
    name: str
    checklist: Union[Unset, UUID] = UNSET
    call: Union[Unset, UUID] = UNSET
    replace: Union[Unset, bool] = False
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        source = self.source.value

        name = self.name

        checklist: Union[Unset, str] = UNSET
        if not isinstance(self.checklist, Unset):
            checklist = str(self.checklist)

        call: Union[Unset, str] = UNSET
        if not isinstance(self.call, Unset):
            call = str(self.call)

        replace = self.replace

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "source": source,
                "name": name,
            }
        )
        if checklist is not UNSET:
            field_dict["checklist"] = checklist
        if call is not UNSET:
            field_dict["call"] = call
        if replace is not UNSET:
            field_dict["replace"] = replace

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        source = StartApplicationFormSourceEnum(d.pop("source"))

        name = d.pop("name")

        _checklist = d.pop("checklist", UNSET)
        checklist: Union[Unset, UUID]
        if isinstance(_checklist, Unset):
            checklist = UNSET
        else:
            checklist = UUID(_checklist)

        _call = d.pop("call", UNSET)
        call: Union[Unset, UUID]
        if isinstance(_call, Unset):
            call = UNSET
        else:
            call = UUID(_call)

        replace = d.pop("replace", UNSET)

        start_application_form_request = cls(
            source=source,
            name=name,
            checklist=checklist,
            call=call,
            replace=replace,
        )

        start_application_form_request.additional_properties = d
        return start_application_form_request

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
