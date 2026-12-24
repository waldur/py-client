import datetime
from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.infosystem_environment_summary import InfosystemEnvironmentSummary


T = TypeVar("T", bound="Infosystem")


@_attrs_define
class Infosystem:
    """
    Attributes:
        url (str):
        uuid (UUID):
        name (str):
        customer (UUID):
        customer_name (str):
        template (Union[None, UUID]):
        template_name (Union[None, str]):
        environments (list['InfosystemEnvironmentSummary']):
        created (datetime.datetime):
        modified (datetime.datetime):
        description (Union[Unset, str]):
        external_ref (Union[Unset, str]): Identifier in an external register, such as RIHA.
    """

    url: str
    uuid: UUID
    name: str
    customer: UUID
    customer_name: str
    template: Union[None, UUID]
    template_name: Union[None, str]
    environments: list["InfosystemEnvironmentSummary"]
    created: datetime.datetime
    modified: datetime.datetime
    description: Union[Unset, str] = UNSET
    external_ref: Union[Unset, str] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        url = self.url

        uuid = str(self.uuid)

        name = self.name

        customer = str(self.customer)

        customer_name = self.customer_name

        template: Union[None, str]
        if isinstance(self.template, UUID):
            template = str(self.template)
        else:
            template = self.template

        template_name: Union[None, str]
        template_name = self.template_name

        environments = []
        for environments_item_data in self.environments:
            environments_item = environments_item_data.to_dict()
            environments.append(environments_item)

        created = self.created.isoformat()

        modified = self.modified.isoformat()

        description = self.description

        external_ref = self.external_ref

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "url": url,
                "uuid": uuid,
                "name": name,
                "customer": customer,
                "customer_name": customer_name,
                "template": template,
                "template_name": template_name,
                "environments": environments,
                "created": created,
                "modified": modified,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if external_ref is not UNSET:
            field_dict["external_ref"] = external_ref

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.infosystem_environment_summary import InfosystemEnvironmentSummary

        d = dict(src_dict)
        url = d.pop("url")

        uuid = UUID(d.pop("uuid"))

        name = d.pop("name")

        customer = UUID(d.pop("customer"))

        customer_name = d.pop("customer_name")

        def _parse_template(data: object) -> Union[None, UUID]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                template_type_0 = UUID(data)

                return template_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, UUID], data)

        template = _parse_template(d.pop("template"))

        def _parse_template_name(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        template_name = _parse_template_name(d.pop("template_name"))

        environments = []
        _environments = d.pop("environments")
        for environments_item_data in _environments:
            environments_item = InfosystemEnvironmentSummary.from_dict(environments_item_data)

            environments.append(environments_item)

        created = isoparse(d.pop("created"))

        modified = isoparse(d.pop("modified"))

        description = d.pop("description", UNSET)

        external_ref = d.pop("external_ref", UNSET)

        infosystem = cls(
            url=url,
            uuid=uuid,
            name=name,
            customer=customer,
            customer_name=customer_name,
            template=template,
            template_name=template_name,
            environments=environments,
            created=created,
            modified=modified,
            description=description,
            external_ref=external_ref,
        )

        infosystem.additional_properties = d
        return infosystem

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
