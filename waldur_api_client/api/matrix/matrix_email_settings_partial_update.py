from http import HTTPStatus
from typing import Any, Union, cast

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.matrix_email_settings import MatrixEmailSettings
from ...models.patched_matrix_email_settings_request import PatchedMatrixEmailSettingsRequest
from ...types import Response


def _get_kwargs(
    *,
    body: PatchedMatrixEmailSettingsRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/api/matrix/email-settings/",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Union[Any, MatrixEmailSettings]:
    if response.status_code == 404:
        raise errors.UnexpectedStatus(response.status_code, response.content, response.url)
    if response.status_code == 200:
        response_200 = MatrixEmailSettings.from_dict(response.json())

        return response_200
    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404
    if response.status_code == 409:
        response_409 = cast(Any, None)
        return response_409
    raise errors.UnexpectedStatus(response.status_code, response.content, response.url)


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[Union[Any, MatrixEmailSettings]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: PatchedMatrixEmailSettingsRequest,
) -> Response[Union[Any, MatrixEmailSettings]]:
    """Update own chat email settings

     Sets the caller's chat email level, or pauses chat mail for up to 7 days. A null or past pause_until
    ends the pause. Refused while staff have chat notifications off.

    Args:
        body (PatchedMatrixEmailSettingsRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Any, MatrixEmailSettings]]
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
    body: PatchedMatrixEmailSettingsRequest,
) -> Union[Any, MatrixEmailSettings]:
    """Update own chat email settings

     Sets the caller's chat email level, or pauses chat mail for up to 7 days. A null or past pause_until
    ends the pause. Refused while staff have chat notifications off.

    Args:
        body (PatchedMatrixEmailSettingsRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Any, MatrixEmailSettings]
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: PatchedMatrixEmailSettingsRequest,
) -> Response[Union[Any, MatrixEmailSettings]]:
    """Update own chat email settings

     Sets the caller's chat email level, or pauses chat mail for up to 7 days. A null or past pause_until
    ends the pause. Refused while staff have chat notifications off.

    Args:
        body (PatchedMatrixEmailSettingsRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Any, MatrixEmailSettings]]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: PatchedMatrixEmailSettingsRequest,
) -> Union[Any, MatrixEmailSettings]:
    """Update own chat email settings

     Sets the caller's chat email level, or pauses chat mail for up to 7 days. A null or past pause_until
    ends the pause. Refused while staff have chat notifications off.

    Args:
        body (PatchedMatrixEmailSettingsRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Any, MatrixEmailSettings]
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
