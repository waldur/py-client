from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.resource_release import ResourceRelease
    from ..models.resource_release_settings import ResourceReleaseSettings
    from ..models.resource_release_target import ResourceReleaseTarget


T = TypeVar("T", bound="ResourceReleaseTargets")


@_attrs_define
class ResourceReleaseTargets:
    """
    Attributes:
        current_version (str): The release the resource runs; empty when none.
        current (Union['ResourceRelease', None]): The offering's release the resource runs, if the offering still has
            it.
        pending_version (str): The release an unfinished order moves the resource to; empty when none.
        settings (ResourceReleaseSettings):
        targets (list['ResourceReleaseTarget']): The releases the resource may move to, newest first.
        change_refusal (str): Why the resource cannot move to another release now: the offering's rules, its
            integration, the resource's state or an unfinished change. Empty when it can move to one of the targets.
    """

    current_version: str
    current: Union["ResourceRelease", None]
    pending_version: str
    settings: "ResourceReleaseSettings"
    targets: list["ResourceReleaseTarget"]
    change_refusal: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.resource_release import ResourceRelease

        current_version = self.current_version

        current: Union[None, dict[str, Any]]
        if isinstance(self.current, ResourceRelease):
            current = self.current.to_dict()
        else:
            current = self.current

        pending_version = self.pending_version

        settings = self.settings.to_dict()

        targets = []
        for targets_item_data in self.targets:
            targets_item = targets_item_data.to_dict()
            targets.append(targets_item)

        change_refusal = self.change_refusal

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "current_version": current_version,
                "current": current,
                "pending_version": pending_version,
                "settings": settings,
                "targets": targets,
                "change_refusal": change_refusal,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.resource_release import ResourceRelease
        from ..models.resource_release_settings import ResourceReleaseSettings
        from ..models.resource_release_target import ResourceReleaseTarget

        d = dict(src_dict)
        current_version = d.pop("current_version")

        def _parse_current(data: object) -> Union["ResourceRelease", None]:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                current_type_1 = ResourceRelease.from_dict(data)

                return current_type_1
            except:  # noqa: E722
                pass
            return cast(Union["ResourceRelease", None], data)

        current = _parse_current(d.pop("current"))

        pending_version = d.pop("pending_version")

        settings = ResourceReleaseSettings.from_dict(d.pop("settings"))

        targets = []
        _targets = d.pop("targets")
        for targets_item_data in _targets:
            targets_item = ResourceReleaseTarget.from_dict(targets_item_data)

            targets.append(targets_item)

        change_refusal = d.pop("change_refusal")

        resource_release_targets = cls(
            current_version=current_version,
            current=current,
            pending_version=pending_version,
            settings=settings,
            targets=targets,
            change_refusal=change_refusal,
        )

        resource_release_targets.additional_properties = d
        return resource_release_targets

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
