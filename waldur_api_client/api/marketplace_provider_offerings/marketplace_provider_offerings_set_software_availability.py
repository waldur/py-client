from http import HTTPStatus
from typing import Any, Union, cast
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.set_software_availability_request import SetSoftwareAvailabilityRequest
from ...models.software_availability_result import SoftwareAvailabilityResult
from ...types import Response


def _get_kwargs(
    uuid: UUID,
    *,
    body: SetSoftwareAvailabilityRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": f"/api/marketplace-provider-offerings/{uuid}/set_software_availability/",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Union[Any, SoftwareAvailabilityResult]:
    if response.status_code == 404:
        raise errors.UnexpectedStatus(response.status_code, response.content, response.url)
    if response.status_code == 200:
        response_200 = SoftwareAvailabilityResult.from_dict(response.json())

        return response_200
    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404
    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400
    if response.status_code == 409:
        response_409 = cast(Any, None)
        return response_409
    raise errors.UnexpectedStatus(response.status_code, response.content, response.url)


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[Union[Any, SoftwareAvailabilityResult]]:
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
    body: SetSoftwareAvailabilityRequest,
) -> Response[Union[Any, SoftwareAvailabilityResult]]:
    """Record which software versions are installed

     Marks versions of a catalog linked to the offering as installed or not installed. The link must
    track installation, or the call must switch tracking on with tracks_installation, which it does in
    the same transaction. Items name a version by package and version, or by Lmod module name; both
    match module_version first, then version. With sync, versions absent from the items become not
    installed. Items that match no version are returned in unmatched rather than rejected.

    Args:
        uuid (UUID):
        body (SetSoftwareAvailabilityRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Any, SoftwareAvailabilityResult]]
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
    body: SetSoftwareAvailabilityRequest,
) -> Union[Any, SoftwareAvailabilityResult]:
    """Record which software versions are installed

     Marks versions of a catalog linked to the offering as installed or not installed. The link must
    track installation, or the call must switch tracking on with tracks_installation, which it does in
    the same transaction. Items name a version by package and version, or by Lmod module name; both
    match module_version first, then version. With sync, versions absent from the items become not
    installed. Items that match no version are returned in unmatched rather than rejected.

    Args:
        uuid (UUID):
        body (SetSoftwareAvailabilityRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Any, SoftwareAvailabilityResult]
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
    body: SetSoftwareAvailabilityRequest,
) -> Response[Union[Any, SoftwareAvailabilityResult]]:
    """Record which software versions are installed

     Marks versions of a catalog linked to the offering as installed or not installed. The link must
    track installation, or the call must switch tracking on with tracks_installation, which it does in
    the same transaction. Items name a version by package and version, or by Lmod module name; both
    match module_version first, then version. With sync, versions absent from the items become not
    installed. Items that match no version are returned in unmatched rather than rejected.

    Args:
        uuid (UUID):
        body (SetSoftwareAvailabilityRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Any, SoftwareAvailabilityResult]]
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
    body: SetSoftwareAvailabilityRequest,
) -> Union[Any, SoftwareAvailabilityResult]:
    """Record which software versions are installed

     Marks versions of a catalog linked to the offering as installed or not installed. The link must
    track installation, or the call must switch tracking on with tracks_installation, which it does in
    the same transaction. Items name a version by package and version, or by Lmod module name; both
    match module_version first, then version. With sync, versions absent from the items become not
    installed. Items that match no version are returned in unmatched rather than rejected.

    Args:
        uuid (UUID):
        body (SetSoftwareAvailabilityRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Any, SoftwareAvailabilityResult]
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            client=client,
            body=body,
        )
    ).parsed
