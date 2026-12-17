from http import HTTPStatus
from typing import Any, Union
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.dr_validation_run import DRValidationRun
from ...models.dr_validation_run_format_enum import DRValidationRunFormatEnum
from ...types import UNSET, Response, Unset


def _get_kwargs(
    uuid: UUID,
    *,
    format_: Union[Unset, DRValidationRunFormatEnum] = UNSET,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    json_format_: Union[Unset, str] = UNSET
    if not isinstance(format_, Unset):
        json_format_ = format_.value

    params["format"] = json_format_

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": f"/api/infosystem-dr-validations/{uuid}/",
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> DRValidationRun:
    if response.status_code == 404:
        raise errors.UnexpectedStatus(response.status_code, response.content, response.url)
    if response.status_code == 200:
        response_200 = DRValidationRun.from_dict(response.json())

        return response_200
    raise errors.UnexpectedStatus(response.status_code, response.content, response.url)


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[DRValidationRun]:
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
    format_: Union[Unset, DRValidationRunFormatEnum] = UNSET,
) -> Response[DRValidationRun]:
    """
    Args:
        uuid (UUID):
        format_ (Union[Unset, DRValidationRunFormatEnum]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DRValidationRun]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        format_=format_,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    uuid: UUID,
    *,
    client: AuthenticatedClient,
    format_: Union[Unset, DRValidationRunFormatEnum] = UNSET,
) -> DRValidationRun:
    """
    Args:
        uuid (UUID):
        format_ (Union[Unset, DRValidationRunFormatEnum]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DRValidationRun
    """

    return sync_detailed(
        uuid=uuid,
        client=client,
        format_=format_,
    ).parsed


async def asyncio_detailed(
    uuid: UUID,
    *,
    client: AuthenticatedClient,
    format_: Union[Unset, DRValidationRunFormatEnum] = UNSET,
) -> Response[DRValidationRun]:
    """
    Args:
        uuid (UUID):
        format_ (Union[Unset, DRValidationRunFormatEnum]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DRValidationRun]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        format_=format_,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    uuid: UUID,
    *,
    client: AuthenticatedClient,
    format_: Union[Unset, DRValidationRunFormatEnum] = UNSET,
) -> DRValidationRun:
    """
    Args:
        uuid (UUID):
        format_ (Union[Unset, DRValidationRunFormatEnum]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DRValidationRun
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            client=client,
            format_=format_,
        )
    ).parsed
