import datetime
from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.dr_validation_verdict_enum import DRValidationVerdictEnum

if TYPE_CHECKING:
    from ..models.dr_validation_level import DRValidationLevel


T = TypeVar("T", bound="DRValidationRun")


@_attrs_define
class DRValidationRun:
    """
    Attributes:
        url (str):
        uuid (UUID):
        environment (UUID):
        environment_name (str):
        customer_uuid (UUID):
        customer_name (str):
        operation (UUID):
        package (Union[None, UUID]):
        revision (str):
        number (int):
        verdict (DRValidationVerdictEnum):
        started_at (Union[None, datetime.datetime]):
        finished_at (Union[None, datetime.datetime]):
        executed (Union[None, int]): How many checks ran.
        clone_seconds (Union[None, int]): How long the restored copy existed, teardown included.
        torn_down (Union[None, bool]): Whether the restored copy was removed.
        report_path (str): The signed report's path in the package store.
        report_sha256 (str):
        signature_algorithm (str):
        public_key_fingerprint (str):
        reason_code (str): Why the operation ended without a summary, when it did: its reason code.
        levels (list['DRValidationLevel']):
        created (datetime.datetime):
    """

    url: str
    uuid: UUID
    environment: UUID
    environment_name: str
    customer_uuid: UUID
    customer_name: str
    operation: UUID
    package: Union[None, UUID]
    revision: str
    number: int
    verdict: DRValidationVerdictEnum
    started_at: Union[None, datetime.datetime]
    finished_at: Union[None, datetime.datetime]
    executed: Union[None, int]
    clone_seconds: Union[None, int]
    torn_down: Union[None, bool]
    report_path: str
    report_sha256: str
    signature_algorithm: str
    public_key_fingerprint: str
    reason_code: str
    levels: list["DRValidationLevel"]
    created: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        url = self.url

        uuid = str(self.uuid)

        environment = str(self.environment)

        environment_name = self.environment_name

        customer_uuid = str(self.customer_uuid)

        customer_name = self.customer_name

        operation = str(self.operation)

        package: Union[None, str]
        if isinstance(self.package, UUID):
            package = str(self.package)
        else:
            package = self.package

        revision = self.revision

        number = self.number

        verdict = self.verdict.value

        started_at: Union[None, str]
        if isinstance(self.started_at, datetime.datetime):
            started_at = self.started_at.isoformat()
        else:
            started_at = self.started_at

        finished_at: Union[None, str]
        if isinstance(self.finished_at, datetime.datetime):
            finished_at = self.finished_at.isoformat()
        else:
            finished_at = self.finished_at

        executed: Union[None, int]
        executed = self.executed

        clone_seconds: Union[None, int]
        clone_seconds = self.clone_seconds

        torn_down: Union[None, bool]
        torn_down = self.torn_down

        report_path = self.report_path

        report_sha256 = self.report_sha256

        signature_algorithm = self.signature_algorithm

        public_key_fingerprint = self.public_key_fingerprint

        reason_code = self.reason_code

        levels = []
        for levels_item_data in self.levels:
            levels_item = levels_item_data.to_dict()
            levels.append(levels_item)

        created = self.created.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "url": url,
                "uuid": uuid,
                "environment": environment,
                "environment_name": environment_name,
                "customer_uuid": customer_uuid,
                "customer_name": customer_name,
                "operation": operation,
                "package": package,
                "revision": revision,
                "number": number,
                "verdict": verdict,
                "started_at": started_at,
                "finished_at": finished_at,
                "executed": executed,
                "clone_seconds": clone_seconds,
                "torn_down": torn_down,
                "report_path": report_path,
                "report_sha256": report_sha256,
                "signature_algorithm": signature_algorithm,
                "public_key_fingerprint": public_key_fingerprint,
                "reason_code": reason_code,
                "levels": levels,
                "created": created,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.dr_validation_level import DRValidationLevel

        d = dict(src_dict)
        url = d.pop("url")

        uuid = UUID(d.pop("uuid"))

        environment = UUID(d.pop("environment"))

        environment_name = d.pop("environment_name")

        customer_uuid = UUID(d.pop("customer_uuid"))

        customer_name = d.pop("customer_name")

        operation = UUID(d.pop("operation"))

        def _parse_package(data: object) -> Union[None, UUID]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                package_type_0 = UUID(data)

                return package_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, UUID], data)

        package = _parse_package(d.pop("package"))

        revision = d.pop("revision")

        number = d.pop("number")

        verdict = DRValidationVerdictEnum(d.pop("verdict"))

        def _parse_started_at(data: object) -> Union[None, datetime.datetime]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                started_at_type_0 = isoparse(data)

                return started_at_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, datetime.datetime], data)

        started_at = _parse_started_at(d.pop("started_at"))

        def _parse_finished_at(data: object) -> Union[None, datetime.datetime]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                finished_at_type_0 = isoparse(data)

                return finished_at_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, datetime.datetime], data)

        finished_at = _parse_finished_at(d.pop("finished_at"))

        def _parse_executed(data: object) -> Union[None, int]:
            if data is None:
                return data
            return cast(Union[None, int], data)

        executed = _parse_executed(d.pop("executed"))

        def _parse_clone_seconds(data: object) -> Union[None, int]:
            if data is None:
                return data
            return cast(Union[None, int], data)

        clone_seconds = _parse_clone_seconds(d.pop("clone_seconds"))

        def _parse_torn_down(data: object) -> Union[None, bool]:
            if data is None:
                return data
            return cast(Union[None, bool], data)

        torn_down = _parse_torn_down(d.pop("torn_down"))

        report_path = d.pop("report_path")

        report_sha256 = d.pop("report_sha256")

        signature_algorithm = d.pop("signature_algorithm")

        public_key_fingerprint = d.pop("public_key_fingerprint")

        reason_code = d.pop("reason_code")

        levels = []
        _levels = d.pop("levels")
        for levels_item_data in _levels:
            levels_item = DRValidationLevel.from_dict(levels_item_data)

            levels.append(levels_item)

        created = isoparse(d.pop("created"))

        dr_validation_run = cls(
            url=url,
            uuid=uuid,
            environment=environment,
            environment_name=environment_name,
            customer_uuid=customer_uuid,
            customer_name=customer_name,
            operation=operation,
            package=package,
            revision=revision,
            number=number,
            verdict=verdict,
            started_at=started_at,
            finished_at=finished_at,
            executed=executed,
            clone_seconds=clone_seconds,
            torn_down=torn_down,
            report_path=report_path,
            report_sha256=report_sha256,
            signature_algorithm=signature_algorithm,
            public_key_fingerprint=public_key_fingerprint,
            reason_code=reason_code,
            levels=levels,
            created=created,
        )

        dr_validation_run.additional_properties = d
        return dr_validation_run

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
