from http import HTTPStatus
from typing import Any, Union
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.dr_recovery_plan import DRRecoveryPlan
from ...types import UNSET, Response, Unset


def _get_kwargs(
    uuid: UUID,
    *,
    profile_uuid: Union[Unset, str] = UNSET,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    params["profile_uuid"] = profile_uuid

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": f"/api/infosystem-environments/{uuid}/dr_recovery_plan/",
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> DRRecoveryPlan:
    if response.status_code == 404:
        raise errors.UnexpectedStatus(response.status_code, response.content, response.url)
    if response.status_code == 200:
        response_200 = DRRecoveryPlan.from_dict(response.json())

        return response_200
    raise errors.UnexpectedStatus(response.status_code, response.content, response.url)


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[DRRecoveryPlan]:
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
    profile_uuid: Union[Unset, str] = UNSET,
) -> Response[DRRecoveryPlan]:
    """The stages a recovery would pass, with the gates between them, an
    estimate of each and its basis, the total against the RTO, and what
    the recovery would miss.

    Args:
        uuid (UUID):
        profile_uuid (Union[Unset, str]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DRRecoveryPlan]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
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
    profile_uuid: Union[Unset, str] = UNSET,
) -> DRRecoveryPlan:
    """The stages a recovery would pass, with the gates between them, an
    estimate of each and its basis, the total against the RTO, and what
    the recovery would miss.

    Args:
        uuid (UUID):
        profile_uuid (Union[Unset, str]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DRRecoveryPlan
    """

    return sync_detailed(
        uuid=uuid,
        client=client,
        profile_uuid=profile_uuid,
    ).parsed


async def asyncio_detailed(
    uuid: UUID,
    *,
    client: AuthenticatedClient,
    profile_uuid: Union[Unset, str] = UNSET,
) -> Response[DRRecoveryPlan]:
    """The stages a recovery would pass, with the gates between them, an
    estimate of each and its basis, the total against the RTO, and what
    the recovery would miss.

    Args:
        uuid (UUID):
        profile_uuid (Union[Unset, str]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DRRecoveryPlan]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        profile_uuid=profile_uuid,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    uuid: UUID,
    *,
    client: AuthenticatedClient,
    profile_uuid: Union[Unset, str] = UNSET,
) -> DRRecoveryPlan:
    """The stages a recovery would pass, with the gates between them, an
    estimate of each and its basis, the total against the RTO, and what
    the recovery would miss.

    Args:
        uuid (UUID):
        profile_uuid (Union[Unset, str]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DRRecoveryPlan
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            client=client,
            profile_uuid=profile_uuid,
        )
    ).parsed
