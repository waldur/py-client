from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.missing_offering_user_kind_enum import MissingOfferingUserKindEnum
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.account_creation_failure import AccountCreationFailure
    from ..models.warning_project import WarningProject


T = TypeVar("T", bound="MissingOfferingUser")


@_attrs_define
class MissingOfferingUser:
    """
    Attributes:
        kind (MissingOfferingUserKindEnum):
        user_uuid (UUID):
        projects (list['WarningProject']):
        last_failure (Union['AccountCreationFailure', None]): The latest reported failure to create the account, if any.
        user_username (Union[Unset, str]): Present when the offering exposes usernames to its provider.
        user_full_name (Union[Unset, str]): Present when the offering exposes full names to its provider and the user is
            not waiting for consent.
        user_email (Union[Unset, str]): Present when the offering exposes emails to its provider and the user is not
            waiting for consent.
    """

    kind: MissingOfferingUserKindEnum
    user_uuid: UUID
    projects: list["WarningProject"]
    last_failure: Union["AccountCreationFailure", None]
    user_username: Union[Unset, str] = UNSET
    user_full_name: Union[Unset, str] = UNSET
    user_email: Union[Unset, str] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.account_creation_failure import AccountCreationFailure

        kind = self.kind.value

        user_uuid = str(self.user_uuid)

        projects = []
        for projects_item_data in self.projects:
            projects_item = projects_item_data.to_dict()
            projects.append(projects_item)

        last_failure: Union[None, dict[str, Any]]
        if isinstance(self.last_failure, AccountCreationFailure):
            last_failure = self.last_failure.to_dict()
        else:
            last_failure = self.last_failure

        user_username = self.user_username

        user_full_name = self.user_full_name

        user_email = self.user_email

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "kind": kind,
                "user_uuid": user_uuid,
                "projects": projects,
                "last_failure": last_failure,
            }
        )
        if user_username is not UNSET:
            field_dict["user_username"] = user_username
        if user_full_name is not UNSET:
            field_dict["user_full_name"] = user_full_name
        if user_email is not UNSET:
            field_dict["user_email"] = user_email

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.account_creation_failure import AccountCreationFailure
        from ..models.warning_project import WarningProject

        d = dict(src_dict)
        kind = MissingOfferingUserKindEnum(d.pop("kind"))

        user_uuid = UUID(d.pop("user_uuid"))

        projects = []
        _projects = d.pop("projects")
        for projects_item_data in _projects:
            projects_item = WarningProject.from_dict(projects_item_data)

            projects.append(projects_item)

        def _parse_last_failure(data: object) -> Union["AccountCreationFailure", None]:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                last_failure_type_1 = AccountCreationFailure.from_dict(data)

                return last_failure_type_1
            except:  # noqa: E722
                pass
            return cast(Union["AccountCreationFailure", None], data)

        last_failure = _parse_last_failure(d.pop("last_failure"))

        user_username = d.pop("user_username", UNSET)

        user_full_name = d.pop("user_full_name", UNSET)

        user_email = d.pop("user_email", UNSET)

        missing_offering_user = cls(
            kind=kind,
            user_uuid=user_uuid,
            projects=projects,
            last_failure=last_failure,
            user_username=user_username,
            user_full_name=user_full_name,
            user_email=user_email,
        )

        missing_offering_user.additional_properties = d
        return missing_offering_user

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
