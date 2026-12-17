from http import HTTPStatus
from typing import Any, Union
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.dr_gate_operation_enum import DRGateOperationEnum
from ...models.dr_plan import DRPlan
from ...types import UNSET, Response, Unset


def _get_kwargs(
    uuid: UUID,
    *,
    operation: Union[Unset, DRGateOperationEnum] = UNSET,
    profile_uuid: Union[Unset, str] = UNSET,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    json_operation: Union[Unset, str] = UNSET
    if not isinstance(operation, Unset):
        json_operation = operation.value

    params["operation"] = json_operation

    params["profile_uuid"] = profile_uuid

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": f"/api/infosystem-environments/{uuid}/dr_plan/",
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> DRPlan:
    if response.status_code == 404:
        raise errors.UnexpectedStatus(response.status_code, response.content, response.url)
    if response.status_code == 200:
        response_200 = DRPlan.from_dict(response.json())

        return response_200
    raise errors.UnexpectedStatus(response.status_code, response.content, response.url)


def _build_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> Response[DRPlan]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    uuid: UUID,
    *,
    client: AuthenticatedClient,
    operation: Union[Unset, DRGateOperationEnum] = UNSET,
    profile_uuid: Union[Unset, str] = UNSET,
) -> Response[DRPlan]:
    """The steps a recover, validate or failback operation runs in
    order, with the policy's gates of that operation between them,
    where another gate may go, the estimates against the RTO, and what
    stands in the way of the operation or its gates.

    Args:
        uuid (UUID):
        operation (Union[Unset, DRGateOperationEnum]):
        profile_uuid (Union[Unset, str]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DRPlan]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        operation=operation,
        profile_uuid=profile_uuid,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    uuid: UUID,
    *,
    client: AuthenticatedClient,
    operation: Union[Unset, DRGateOperationEnum] = UNSET,
    profile_uuid: Union[Unset, str] = UNSET,
) -> DRPlan:
    """The steps a recover, validate or failback operation runs in
    order, with the policy's gates of that operation between them,
    where another gate may go, the estimates against the RTO, and what
    stands in the way of the operation or its gates.

    Args:
        uuid (UUID):
        operation (Union[Unset, DRGateOperationEnum]):
        profile_uuid (Union[Unset, str]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DRPlan
    """

    return sync_detailed(
        uuid=uuid,
        client=client,
        operation=operation,
        profile_uuid=profile_uuid,
    ).parsed


async def asyncio_detailed(
    uuid: UUID,
    *,
    client: AuthenticatedClient,
    operation: Union[Unset, DRGateOperationEnum] = UNSET,
    profile_uuid: Union[Unset, str] = UNSET,
) -> Response[DRPlan]:
    """The steps a recover, validate or failback operation runs in
    order, with the policy's gates of that operation between them,
    where another gate may go, the estimates against the RTO, and what
    stands in the way of the operation or its gates.

    Args:
        uuid (UUID):
        operation (Union[Unset, DRGateOperationEnum]):
        profile_uuid (Union[Unset, str]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DRPlan]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        operation=operation,
        profile_uuid=profile_uuid,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    uuid: UUID,
    *,
    client: AuthenticatedClient,
    operation: Union[Unset, DRGateOperationEnum] = UNSET,
    profile_uuid: Union[Unset, str] = UNSET,
) -> DRPlan:
    """The steps a recover, validate or failback operation runs in
    order, with the policy's gates of that operation between them,
    where another gate may go, the estimates against the RTO, and what
    stands in the way of the operation or its gates.

    Args:
        uuid (UUID):
        operation (Union[Unset, DRGateOperationEnum]):
        profile_uuid (Union[Unset, str]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DRPlan
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            client=client,
            operation=operation,
            profile_uuid=profile_uuid,
        )
    ).parsed
