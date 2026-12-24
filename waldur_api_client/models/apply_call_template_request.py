from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ApplyCallTemplateRequest")


@_attrs_define
class ApplyCallTemplateRequest:
    """
    Attributes:
        template (UUID): Published call template to take the workflow from.
        set_evaluation_start (Union[Unset, bool]): Agree to have the call start evaluation at the cut-off when the
            template has steps run once per round, which need it. Without it such a template is refused on a call that
            starts evaluation on submission; other templates never change the setting. Default: False.
    """

    template: UUID
    set_evaluation_start: Union[Unset, bool] = False
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        template = str(self.template)

        set_evaluation_start = self.set_evaluation_start

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "template": template,
            }
        )
        if set_evaluation_start is not UNSET:
            field_dict["set_evaluation_start"] = set_evaluation_start

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        template = UUID(d.pop("template"))

        set_evaluation_start = d.pop("set_evaluation_start", UNSET)

        apply_call_template_request = cls(
            template=template,
            set_evaluation_start=set_evaluation_start,
        )

        apply_call_template_request.additional_properties = d
        return apply_call_template_request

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
