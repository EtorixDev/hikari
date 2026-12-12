# Copyright (c) 2020 Nekokatt
# Copyright (c) 2021-present davfsa
#
# Permission is hereby granted, free of charge, to any person obtaining a copy
# of this software and associated documentation files (the "Software"), to deal
# in the Software without restriction, including without limitation the rights
# to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
# copies of the Software, and to permit persons to whom the Software is
# furnished to do so, subject to the following conditions:
#
# The above copyright notice and this permission notice shall be included in all
# copies or substantial portions of the Software.
#
# THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
# IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
# FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
# AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
# LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
# OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
# SOFTWARE.
"""Deserialize user data shared by entity and event factories."""

from __future__ import annotations

__all__: typing.Sequence[str] = ("deserialize_collectibles",)

import typing

from hikari import snowflakes
from hikari import users

if typing.TYPE_CHECKING:
    from hikari.internal import data_binding


def deserialize_collectibles(payload: data_binding.JSONObject | None) -> users.Collectibles | None:
    """Deserialize profile collectibles, returning [`None`][] for an empty or null payload."""
    if not payload:
        return None

    nameplate = None
    if raw_nameplate := payload.get("nameplate"):
        nameplate = users.Nameplate(
            sku_id=snowflakes.Snowflake(raw_nameplate["sku_id"]),
            asset=raw_nameplate["asset"],
            label=raw_nameplate["label"],
            palette=users.NameplatePalette(raw_nameplate["palette"]),
        )

    return users.Collectibles(nameplate=nameplate)
