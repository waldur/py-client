from http import HTTPStatus
from typing import Any, Union
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.protected_call import ProtectedCall
from ...models.start_application_form_request import StartApplicationFormRequest
from ...types import Response


def _get_kwargs(
    uuid: UUID,
    *,
    body: StartApplicationFormRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": f"/api/proposal-protected-calls/{uuid}/start_application_form/",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> ProtectedCall:
    if response.status_code == 404:
        raise errors.UnexpectedStatus(response.status_code, response.content, response.url)
    if response.status_code == 200:
        response_200 = ProtectedCall.from_dict(response.json())

        return response_200
    raise errors.UnexpectedStatus(response.status_code, response.content, response.url)


def _build_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> Response[ProtectedCall]:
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
    body: StartApplicationFormRequest,
) -> Response[ProtectedCall]:
    """Give the call an application form of its own: a copy of a template, a copy of another call's
    application form, or a blank form. Questions, options, sections and conditions are copied; answers
    never are. A call that already has a form needs replace=true: the replaced form is deleted when it
    was the call's own and nothing else uses it, and only detached otherwise. A name another form the
    call can use has already gets the call's name appended. Refused once the call has proposals, when
    its form is not the one named in replacing, or when its form changed since the request was checked.

    Args:
        uuid (UUID):
        body (StartApplicationFormRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProtectedCall]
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
    body: StartApplicationFormRequest,
) -> ProtectedCall:
    """Give the call an application form of its own: a copy of a template, a copy of another call's
    application form, or a blank form. Questions, options, sections and conditions are copied; answers
    never are. A call that already has a form needs replace=true: the replaced form is deleted when it
    was the call's own and nothing else uses it, and only detached otherwise. A name another form the
    call can use has already gets the call's name appended. Refused once the call has proposals, when
    its form is not the one named in replacing, or when its form changed since the request was checked.

    Args:
        uuid (UUID):
        body (StartApplicationFormRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProtectedCall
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
    body: StartApplicationFormRequest,
) -> Response[ProtectedCall]:
    """Give the call an application form of its own: a copy of a template, a copy of another call's
    application form, or a blank form. Questions, options, sections and conditions are copied; answers
    never are. A call that already has a form needs replace=true: the replaced form is deleted when it
    was the call's own and nothing else uses it, and only detached otherwise. A name another form the
    call can use has already gets the call's name appended. Refused once the call has proposals, when
    its form is not the one named in replacing, or when its form changed since the request was checked.

    Args:
        uuid (UUID):
        body (StartApplicationFormRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProtectedCall]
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
    body: StartApplicationFormRequest,
) -> ProtectedCall:
    """Give the call an application form of its own: a copy of a template, a copy of another call's
    application form, or a blank form. Questions, options, sections and conditions are copied; answers
    never are. A call that already has a form needs replace=true: the replaced form is deleted when it
    was the call's own and nothing else uses it, and only detached otherwise. A name another form the
    call can use has already gets the call's name appended. Refused once the call has proposals, when
    its form is not the one named in replacing, or when its form changed since the request was checked.

    Args:
        uuid (UUID):
        body (StartApplicationFormRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProtectedCall
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            client=client,
            body=body,
        )
    ).parsed
