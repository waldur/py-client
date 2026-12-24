from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SupplierDetails")


@_attrs_define
class SupplierDetails:
    """
    Attributes:
        name (Union[Unset, str]):
        address (Union[Unset, str]):
        street (Union[Unset, str]):
        house_nr (Union[Unset, str]):
        city (Union[Unset, str]):
        postal (Union[Unset, str]):
        country (Union[Unset, str]):
        phone_number (Union[Unset, str]):
        email (Union[Unset, str]):
        vat_code (Union[Unset, str]): VAT number
        registration_code (Union[Unset, str]): Company registration number
        contact_details (Union[Unset, str]):
    """

    name: Union[Unset, str] = UNSET
    address: Union[Unset, str] = UNSET
    street: Union[Unset, str] = UNSET
    house_nr: Union[Unset, str] = UNSET
    city: Union[Unset, str] = UNSET
    postal: Union[Unset, str] = UNSET
    country: Union[Unset, str] = UNSET
    phone_number: Union[Unset, str] = UNSET
    email: Union[Unset, str] = UNSET
    vat_code: Union[Unset, str] = UNSET
    registration_code: Union[Unset, str] = UNSET
    contact_details: Union[Unset, str] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        address = self.address

        street = self.street

        house_nr = self.house_nr

        city = self.city

        postal = self.postal

        country = self.country

        phone_number = self.phone_number

        email = self.email

        vat_code = self.vat_code

        registration_code = self.registration_code

        contact_details = self.contact_details

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if address is not UNSET:
            field_dict["address"] = address
        if street is not UNSET:
            field_dict["street"] = street
        if house_nr is not UNSET:
            field_dict["house_nr"] = house_nr
        if city is not UNSET:
            field_dict["city"] = city
        if postal is not UNSET:
            field_dict["postal"] = postal
        if country is not UNSET:
            field_dict["country"] = country
        if phone_number is not UNSET:
            field_dict["phone_number"] = phone_number
        if email is not UNSET:
            field_dict["email"] = email
        if vat_code is not UNSET:
            field_dict["vat_code"] = vat_code
        if registration_code is not UNSET:
            field_dict["registration_code"] = registration_code
        if contact_details is not UNSET:
            field_dict["contact_details"] = contact_details

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name", UNSET)

        address = d.pop("address", UNSET)

        street = d.pop("street", UNSET)

        house_nr = d.pop("house_nr", UNSET)

        city = d.pop("city", UNSET)

        postal = d.pop("postal", UNSET)

        country = d.pop("country", UNSET)

        phone_number = d.pop("phone_number", UNSET)

        email = d.pop("email", UNSET)

        vat_code = d.pop("vat_code", UNSET)

        registration_code = d.pop("registration_code", UNSET)

        contact_details = d.pop("contact_details", UNSET)

        supplier_details = cls(
            name=name,
            address=address,
            street=street,
            house_nr=house_nr,
            city=city,
            postal=postal,
            country=country,
            phone_number=phone_number,
            email=email,
            vat_code=vat_code,
            registration_code=registration_code,
            contact_details=contact_details,
        )

        supplier_details.additional_properties = d
        return supplier_details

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
