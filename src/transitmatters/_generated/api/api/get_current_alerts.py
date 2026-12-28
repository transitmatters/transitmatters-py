from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.live_alert import LiveAlert
from ...types import Unset


def _get_kwargs(
    *,
    route: None | str | Unset = UNSET,
    route_type: None | str | Unset = UNSET,
    activity: None | str | Unset = UNSET,
    stop: None | str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_route: None | str | Unset
    if isinstance(route, Unset):
        json_route = UNSET
    else:
        json_route = route
    params["route"] = json_route

    json_route_type: None | str | Unset
    if isinstance(route_type, Unset):
        json_route_type = UNSET
    else:
        json_route_type = route_type
    params["route_type"] = json_route_type

    json_activity: None | str | Unset
    if isinstance(activity, Unset):
        json_activity = UNSET
    else:
        json_activity = activity
    params["activity"] = json_activity

    json_stop: None | str | Unset
    if isinstance(stop, Unset):
        json_stop = UNSET
    else:
        json_stop = stop
    params["stop"] = json_stop

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/alerts",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> list[LiveAlert] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for componentsschemas_live_alerts_response_item_data in _response_200:
            componentsschemas_live_alerts_response_item = LiveAlert.from_dict(
                componentsschemas_live_alerts_response_item_data
            )

            response_200.append(componentsschemas_live_alerts_response_item)

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[list[LiveAlert]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    route: None | str | Unset = UNSET,
    route_type: None | str | Unset = UNSET,
    activity: None | str | Unset = UNSET,
    stop: None | str | Unset = UNSET,
) -> Response[list[LiveAlert]]:
    """Fetch current live alerts from the MBTA v3 API.

    Args:
        route (None | str | Unset):
        route_type (None | str | Unset):
        activity (None | str | Unset):
        stop (None | str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[LiveAlert]]
    """

    kwargs = _get_kwargs(
        route=route,
        route_type=route_type,
        activity=activity,
        stop=stop,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    route: None | str | Unset = UNSET,
    route_type: None | str | Unset = UNSET,
    activity: None | str | Unset = UNSET,
    stop: None | str | Unset = UNSET,
) -> list[LiveAlert] | None:
    """Fetch current live alerts from the MBTA v3 API.

    Args:
        route (None | str | Unset):
        route_type (None | str | Unset):
        activity (None | str | Unset):
        stop (None | str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[LiveAlert]
    """

    return sync_detailed(
        client=client,
        route=route,
        route_type=route_type,
        activity=activity,
        stop=stop,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    route: None | str | Unset = UNSET,
    route_type: None | str | Unset = UNSET,
    activity: None | str | Unset = UNSET,
    stop: None | str | Unset = UNSET,
) -> Response[list[LiveAlert]]:
    """Fetch current live alerts from the MBTA v3 API.

    Args:
        route (None | str | Unset):
        route_type (None | str | Unset):
        activity (None | str | Unset):
        stop (None | str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[LiveAlert]]
    """

    kwargs = _get_kwargs(
        route=route,
        route_type=route_type,
        activity=activity,
        stop=stop,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    route: None | str | Unset = UNSET,
    route_type: None | str | Unset = UNSET,
    activity: None | str | Unset = UNSET,
    stop: None | str | Unset = UNSET,
) -> list[LiveAlert] | None:
    """Fetch current live alerts from the MBTA v3 API.

    Args:
        route (None | str | Unset):
        route_type (None | str | Unset):
        activity (None | str | Unset):
        stop (None | str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[LiveAlert]
    """

    return (
        await asyncio_detailed(
            client=client,
            route=route,
            route_type=route_type,
            activity=activity,
            stop=stop,
        )
    ).parsed
