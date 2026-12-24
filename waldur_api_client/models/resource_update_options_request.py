from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.resource_update_options_request_options_type_0 import ResourceUpdateOptionsRequestOptionsType0


T = TypeVar("T", bound="ResourceUpdateOptionsRequest")


@_attrs_define
class ResourceUpdateOptionsRequest:
    """
    Attributes:
        options (Union['ResourceUpdateOptionsRequestOptionsType0', None, Unset]):
        accepting_terms_of_service (Union[Unset, bool]): Records the caller's consent to the offering's active Terms of
            Service. Send true only when the user has seen and accepted them, never as a default of a client or integration:
            the action does not need it. Default: False.
    """

    options: Union["ResourceUpdateOptionsRequestOptionsType0", None, Unset] = UNSET
    accepting_terms_of_service: Union[Unset, bool] = False
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.resource_update_options_request_options_type_0 import ResourceUpdateOptionsRequestOptionsType0

        options: Union[None, Unset, dict[str, Any]]
        if isinstance(self.options, Unset):
            options = UNSET
        elif isinstance(self.options, ResourceUpdateOptionsRequestOptionsType0):
            options = self.options.to_dict()
        else:
            options = self.options

        accepting_terms_of_service = self.accepting_terms_of_service

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if options is not UNSET:
            field_dict["options"] = options
        if accepting_terms_of_service is not UNSET:
            field_dict["accepting_terms_of_service"] = accepting_terms_of_service

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.resource_update_options_request_options_type_0 import ResourceUpdateOptionsRequestOptionsType0

        d = dict(src_dict)

        def _parse_options(data: object) -> Union["ResourceUpdateOptionsRequestOptionsType0", None, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                options_type_0 = ResourceUpdateOptionsRequestOptionsType0.from_dict(data)

                return options_type_0
            except:  # noqa: E722
                pass
            return cast(Union["ResourceUpdateOptionsRequestOptionsType0", None, Unset], data)

        options = _parse_options(d.pop("options", UNSET))

        accepting_terms_of_service = d.pop("accepting_terms_of_service", UNSET)

        resource_update_options_request = cls(
            options=options,
            accepting_terms_of_service=accepting_terms_of_service,
        )

        resource_update_options_request.additional_properties = d
        return resource_update_options_request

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
