from http import HTTPStatus
from typing import Any, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.detect_proposed_result import DetectProposedResult
from ...models.detect_request_request import DetectRequestRequest
from ...types import Response


def _get_kwargs(
    *,
    body: DetectRequestRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/infosystem-environments/detect_dependencies/",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> DetectProposedResult:
    if response.status_code == 404:
        raise errors.UnexpectedStatus(response.status_code, response.content, response.url)
    if response.status_code == 200:
        response_200 = DetectProposedResult.from_dict(response.json())

        return response_200
    raise errors.UnexpectedStatus(response.status_code, response.content, response.url)


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[DetectProposedResult]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: DetectRequestRequest,
) -> Response[DetectProposedResult]:
    """Suggest dependencies between proposed components, each a name and the resources it would hold,
    before the infosystem exists. Read from the security-group rules of the OpenStack instances among
    the resources. Nothing is saved.

    Args:
        body (DetectRequestRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DetectProposedResult]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    body: DetectRequestRequest,
) -> DetectProposedResult:
    """Suggest dependencies between proposed components, each a name and the resources it would hold,
    before the infosystem exists. Read from the security-group rules of the OpenStack instances among
    the resources. Nothing is saved.

    Args:
        body (DetectRequestRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DetectProposedResult
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: DetectRequestRequest,
) -> Response[DetectProposedResult]:
    """Suggest dependencies between proposed components, each a name and the resources it would hold,
    before the infosystem exists. Read from the security-group rules of the OpenStack instances among
    the resources. Nothing is saved.

    Args:
        body (DetectRequestRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DetectProposedResult]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: DetectRequestRequest,
) -> DetectProposedResult:
    """Suggest dependencies between proposed components, each a name and the resources it would hold,
    before the infosystem exists. Read from the security-group rules of the OpenStack instances among
    the resources. Nothing is saved.

    Args:
        body (DetectRequestRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DetectProposedResult
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
