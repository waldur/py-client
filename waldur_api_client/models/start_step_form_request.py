from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.start_step_form_source_enum import StartStepFormSourceEnum
from ..types import UNSET, Unset

T = TypeVar("T", bound="StartStepFormRequest")


@_attrs_define
class StartStepFormRequest:
    """
    Attributes:
        source (StartStepFormSourceEnum):
        name (str):
        checklist (Union[Unset, UUID]): The template, with source=template: a step form the portal shares or one of the
            call's organization, which no other call owns. The step's current form is accepted too.
        step (Union[Unset, UUID]): The step whose form is copied, with source=step: a step of this call, this one
            included, or of another call the user may update.
        replace (Union[Unset, bool]): Confirms replacing the form the step uses now. The replaced form is deleted when
            it was the call's own, nothing else uses it and it holds no answers, and only detached otherwise. Default:
            False.
        replacing (Union[None, UUID, Unset]): The form the user agreed to replace: the step's form as the user saw it,
            null for none. Refused when the step uses another form by now. Left out, the form the step uses when the request
            arrives is replaced.
    """

    source: StartStepFormSourceEnum
    name: str
    checklist: Union[Unset, UUID] = UNSET
    step: Union[Unset, UUID] = UNSET
    replace: Union[Unset, bool] = False
    replacing: Union[None, UUID, Unset] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        source = self.source.value

        name = self.name

        checklist: Union[Unset, str] = UNSET
        if not isinstance(self.checklist, Unset):
            checklist = str(self.checklist)

        step: Union[Unset, str] = UNSET
        if not isinstance(self.step, Unset):
            step = str(self.step)

        replace = self.replace

        replacing: Union[None, Unset, str]
        if isinstance(self.replacing, Unset):
            replacing = UNSET
        elif isinstance(self.replacing, UUID):
            replacing = str(self.replacing)
        else:
            replacing = self.replacing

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
        if step is not UNSET:
            field_dict["step"] = step
        if replace is not UNSET:
            field_dict["replace"] = replace
        if replacing is not UNSET:
            field_dict["replacing"] = replacing

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        source = StartStepFormSourceEnum(d.pop("source"))

        name = d.pop("name")

        _checklist = d.pop("checklist", UNSET)
        checklist: Union[Unset, UUID]
        if isinstance(_checklist, Unset):
            checklist = UNSET
        else:
            checklist = UUID(_checklist)

        _step = d.pop("step", UNSET)
        step: Union[Unset, UUID]
        if isinstance(_step, Unset):
            step = UNSET
        else:
            step = UUID(_step)

        replace = d.pop("replace", UNSET)

        def _parse_replacing(data: object) -> Union[None, UUID, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                replacing_type_0 = UUID(data)

                return replacing_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, UUID, Unset], data)

        replacing = _parse_replacing(d.pop("replacing", UNSET))

        start_step_form_request = cls(
            source=source,
            name=name,
            checklist=checklist,
            step=step,
            replace=replace,
            replacing=replacing,
        )

        start_step_form_request.additional_properties = d
        return start_step_form_request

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
