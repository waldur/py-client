from http import HTTPStatus
from typing import Any, Union
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.limit_change_estimate_request_request import LimitChangeEstimateRequestRequest
from ...models.limit_change_estimate_response import LimitChangeEstimateResponse
from ...types import Response


def _get_kwargs(
    uuid: UUID,
    *,
    body: LimitChangeEstimateRequestRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": f"/api/marketplace-resources/{uuid}/estimate_limit_change/",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> LimitChangeEstimateResponse:
    if response.status_code == 404:
        raise errors.UnexpectedStatus(response.status_code, response.content, response.url)
    if response.status_code == 200:
        response_200 = LimitChangeEstimateResponse.from_dict(response.json())

        return response_200
    raise errors.UnexpectedStatus(response.status_code, response.content, response.url)


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[LimitChangeEstimateResponse]:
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
    body: LimitChangeEstimateRequestRequest,
) -> Response[LimitChangeEstimateResponse]:
    """Estimate the charge for a prepaid limit change

     Prices a change of a prepaid resource's limits outside a renewal as the invoice will: the difference
    for the calendar months left of the term, a partial month as the fraction of its own days, with the
    volume discount known now. A lower limit is a credit.

    Args:
        uuid (UUID):
        body (LimitChangeEstimateRequestRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[LimitChangeEstimateResponse]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    uuid: UUID,
    *,
    client: AuthenticatedClient,
    body: LimitChangeEstimateRequestRequest,
) -> LimitChangeEstimateResponse:
    """Estimate the charge for a prepaid limit change

     Prices a change of a prepaid resource's limits outside a renewal as the invoice will: the difference
    for the calendar months left of the term, a partial month as the fraction of its own days, with the
    volume discount known now. A lower limit is a credit.

    Args:
        uuid (UUID):
        body (LimitChangeEstimateRequestRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        LimitChangeEstimateResponse
    """

    return sync_detailed(
        uuid=uuid,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    uuid: UUID,
    *,
    client: AuthenticatedClient,
    body: LimitChangeEstimateRequestRequest,
) -> Response[LimitChangeEstimateResponse]:
    """Estimate the charge for a prepaid limit change

     Prices a change of a prepaid resource's limits outside a renewal as the invoice will: the difference
    for the calendar months left of the term, a partial month as the fraction of its own days, with the
    volume discount known now. A lower limit is a credit.

    Args:
        uuid (UUID):
        body (LimitChangeEstimateRequestRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[LimitChangeEstimateResponse]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    uuid: UUID,
    *,
    client: AuthenticatedClient,
    body: LimitChangeEstimateRequestRequest,
) -> LimitChangeEstimateResponse:
    """Estimate the charge for a prepaid limit change

     Prices a change of a prepaid resource's limits outside a renewal as the invoice will: the difference
    for the calendar months left of the term, a partial month as the fraction of its own days, with the
    volume discount known now. A lower limit is a credit.

    Args:
        uuid (UUID):
        body (LimitChangeEstimateRequestRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        LimitChangeEstimateResponse
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            client=client,
            body=body,
        )
    ).parsed
