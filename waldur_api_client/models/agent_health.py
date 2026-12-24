import datetime
from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.agent_health_problem_enum import AgentHealthProblemEnum

T = TypeVar("T", bound="AgentHealth")


@_attrs_define
class AgentHealth:
    """
    Attributes:
        uuid (str):
        name (str):
        version (str):
        last_run (Union[None, datetime.datetime]):
        problems (list[AgentHealthProblemEnum]):
    """

    uuid: str
    name: str
    version: str
    last_run: Union[None, datetime.datetime]
    problems: list[AgentHealthProblemEnum]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        uuid = self.uuid

        name = self.name

        version = self.version

        last_run: Union[None, str]
        if isinstance(self.last_run, datetime.datetime):
            last_run = self.last_run.isoformat()
        else:
            last_run = self.last_run

        problems = []
        for problems_item_data in self.problems:
            problems_item = problems_item_data.value
            problems.append(problems_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "uuid": uuid,
                "name": name,
                "version": version,
                "last_run": last_run,
                "problems": problems,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        uuid = d.pop("uuid")

        name = d.pop("name")

        version = d.pop("version")

        def _parse_last_run(data: object) -> Union[None, datetime.datetime]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_run_type_0 = isoparse(data)

                return last_run_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, datetime.datetime], data)

        last_run = _parse_last_run(d.pop("last_run"))

        problems = []
        _problems = d.pop("problems")
        for problems_item_data in _problems:
            problems_item = AgentHealthProblemEnum(problems_item_data)

            problems.append(problems_item)

        agent_health = cls(
            uuid=uuid,
            name=name,
            version=version,
            last_run=last_run,
            problems=problems,
        )

        agent_health.additional_properties = d
        return agent_health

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
