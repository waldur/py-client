import json
from collections.abc import Mapping as _Mapping
from io import BytesIO
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .. import types
from ..types import UNSET, File, Unset

if TYPE_CHECKING:
    from ..models.resource_update_limits_request_multipart_limits import ResourceUpdateLimitsRequestMultipartLimits


T = TypeVar("T", bound="ResourceUpdateLimitsRequestMultipart")


@_attrs_define
class ResourceUpdateLimitsRequestMultipart:
    """
    Attributes:
        limits (ResourceUpdateLimitsRequestMultipartLimits):
        request_comment (Union[None, Unset, str]):
        attachment (Union[Unset, File]): Optional PDF attachment for the limit update request.
        accepting_terms_of_service (Union[Unset, bool]): Records the caller's consent to the offering's active Terms of
            Service. Send true only when the user has seen and accepted them, never as a default of a client or integration:
            the action does not need it. Default: False.
    """

    limits: "ResourceUpdateLimitsRequestMultipartLimits"
    request_comment: Union[None, Unset, str] = UNSET
    attachment: Union[Unset, File] = UNSET
    accepting_terms_of_service: Union[Unset, bool] = False
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        limits = self.limits.to_dict()

        request_comment: Union[None, Unset, str]
        if isinstance(self.request_comment, Unset):
            request_comment = UNSET
        else:
            request_comment = self.request_comment

        attachment: Union[Unset, types.FileTypes] = UNSET
        if not isinstance(self.attachment, Unset):
            attachment = self.attachment.to_tuple()

        accepting_terms_of_service = self.accepting_terms_of_service

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "limits": limits,
            }
        )
        if request_comment is not UNSET:
            field_dict["request_comment"] = request_comment
        if attachment is not UNSET:
            field_dict["attachment"] = attachment
        if accepting_terms_of_service is not UNSET:
            field_dict["accepting_terms_of_service"] = accepting_terms_of_service

        return field_dict

    def to_multipart(self) -> types.RequestFiles:
        files: types.RequestFiles = []

        files.append(("limits", (None, json.dumps(self.limits.to_dict()).encode(), "application/json")))

        if not isinstance(self.request_comment, Unset):
            if isinstance(self.request_comment, str):
                files.append(("request_comment", (None, str(self.request_comment).encode(), "text/plain")))
            else:
                files.append(("request_comment", (None, str(self.request_comment).encode(), "text/plain")))

        if not isinstance(self.attachment, Unset):
            files.append(("attachment", self.attachment.to_tuple()))

        if not isinstance(self.accepting_terms_of_service, Unset):
            files.append(
                ("accepting_terms_of_service", (None, str(self.accepting_terms_of_service).encode(), "text/plain"))
            )

        for prop_name, prop in self.additional_properties.items():
            files.append((prop_name, (None, str(prop).encode(), "text/plain")))

        return files

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.resource_update_limits_request_multipart_limits import ResourceUpdateLimitsRequestMultipartLimits

        d = dict(src_dict)
        limits = ResourceUpdateLimitsRequestMultipartLimits.from_dict(d.pop("limits"))

        def _parse_request_comment(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        request_comment = _parse_request_comment(d.pop("request_comment", UNSET))

        _attachment = d.pop("attachment", UNSET)
        attachment: Union[Unset, File]
        if isinstance(_attachment, Unset):
            attachment = UNSET
        else:
            attachment = File(payload=BytesIO(_attachment))

        accepting_terms_of_service = d.pop("accepting_terms_of_service", UNSET)

        resource_update_limits_request_multipart = cls(
            limits=limits,
            request_comment=request_comment,
            attachment=attachment,
            accepting_terms_of_service=accepting_terms_of_service,
        )

        resource_update_limits_request_multipart.additional_properties = d
        return resource_update_limits_request_multipart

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
