from http import HTTPStatus
from typing import Any, Union
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.extend_contributions_request import ExtendContributionsRequest
from ...models.extend_contributions_response import ExtendContributionsResponse
from ...types import Response


def _get_kwargs(
    uuid: UUID,
    *,
    body: ExtendContributionsRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": f"/api/proposal-protected-calls/{uuid}/extend_contributions/",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> ExtendContributionsResponse:
    if response.status_code == 404:
        raise errors.UnexpectedStatus(response.status_code, response.content, response.url)
    if response.status_code == 200:
        response_200 = ExtendContributionsResponse.from_dict(response.json())

        return response_200
    raise errors.UnexpectedStatus(response.status_code, response.content, response.url)


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[ExtendContributionsResponse]:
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
    body: ExtendContributionsRequest,
) -> Response[ExtendContributionsResponse]:
    """Give several open contributions to the call's proposals one due date, later than the deadline of
    each one's step: one evaluator's contributions on selected proposals, say. Each is extended as
    extend_contribution on its proposal extends it, in its own transaction, so one refused does not undo
    the others; each comes back extended, with the date it was due before, or refused with the reason,
    in the order named. Of a contribution not of the call, or on a proposal the caller may not act on
    (one on whose applicant team they are), only its id and the reason are told. Up to 200 contributions
    at once.

    Args:
        uuid (UUID):
        body (ExtendContributionsRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ExtendContributionsResponse]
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
    body: ExtendContributionsRequest,
) -> ExtendContributionsResponse:
    """Give several open contributions to the call's proposals one due date, later than the deadline of
    each one's step: one evaluator's contributions on selected proposals, say. Each is extended as
    extend_contribution on its proposal extends it, in its own transaction, so one refused does not undo
    the others; each comes back extended, with the date it was due before, or refused with the reason,
    in the order named. Of a contribution not of the call, or on a proposal the caller may not act on
    (one on whose applicant team they are), only its id and the reason are told. Up to 200 contributions
    at once.

    Args:
        uuid (UUID):
        body (ExtendContributionsRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ExtendContributionsResponse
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
    body: ExtendContributionsRequest,
) -> Response[ExtendContributionsResponse]:
    """Give several open contributions to the call's proposals one due date, later than the deadline of
    each one's step: one evaluator's contributions on selected proposals, say. Each is extended as
    extend_contribution on its proposal extends it, in its own transaction, so one refused does not undo
    the others; each comes back extended, with the date it was due before, or refused with the reason,
    in the order named. Of a contribution not of the call, or on a proposal the caller may not act on
    (one on whose applicant team they are), only its id and the reason are told. Up to 200 contributions
    at once.

    Args:
        uuid (UUID):
        body (ExtendContributionsRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ExtendContributionsResponse]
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
    body: ExtendContributionsRequest,
) -> ExtendContributionsResponse:
    """Give several open contributions to the call's proposals one due date, later than the deadline of
    each one's step: one evaluator's contributions on selected proposals, say. Each is extended as
    extend_contribution on its proposal extends it, in its own transaction, so one refused does not undo
    the others; each comes back extended, with the date it was due before, or refused with the reason,
    in the order named. Of a contribution not of the call, or on a proposal the caller may not act on
    (one on whose applicant team they are), only its id and the reason are told. Up to 200 contributions
    at once.

    Args:
        uuid (UUID):
        body (ExtendContributionsRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ExtendContributionsResponse
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            client=client,
            body=body,
        )
    ).parsed
