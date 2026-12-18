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
"""Components returned in a submitted modal.

Use [`hikari.interactions.modal_interactions.ModalInteraction.get_input`][] to
look up an input by its custom ID. The components in the submission retain
their layout, including labels, text displays and legacy action rows.
"""

from __future__ import annotations

__all__: typing.Sequence[str] = (
    "ModalChannelSelectMenuComponent",
    "ModalCheckboxComponent",
    "ModalCheckboxGroupComponent",
    "ModalColorPickerComponent",
    "ModalFileUploadComponent",
    "ModalLabelComponent",
    "ModalLabelComponentTypesT",
    "ModalMentionableSelectMenuComponent",
    "ModalRadioGroupComponent",
    "ModalRoleSelectMenuComponent",
    "ModalSelectMenuComponent",
    "ModalTextDisplayComponent",
    "ModalTextInputComponent",
    "ModalTextSelectMenuComponent",
    "ModalUserSelectMenuComponent",
    "TopLevelModalComponentTypesT",
)

import typing

import attrs

from hikari import components
from hikari import snowflakes
from hikari.components import TextInputComponent as ModalTextInputComponent

if typing.TYPE_CHECKING:
    from hikari import colors

SelectValueT = typing.TypeVar("SelectValueT", str, snowflakes.Snowflake)


@attrs.define(kw_only=True, weakref_slot=False)
class ModalSelectMenuComponent(components.PartialComponent, typing.Generic[SelectValueT]):
    """A select menu submitted in a modal."""

    custom_id: str = attrs.field()
    """The developer-defined identifier for this select menu."""

    values: typing.Sequence[SelectValueT] = attrs.field()
    """The selected values, in submission order.

    Text menus return option values. Other menus return IDs that can be
    looked up in [`hikari.interactions.modal_interactions.ModalInteraction.resolved`][].
    """


@attrs.define(kw_only=True, weakref_slot=False)
class ModalTextSelectMenuComponent(ModalSelectMenuComponent[str]):
    """A submitted text select menu with the selected option values."""


@attrs.define(kw_only=True, weakref_slot=False)
class ModalUserSelectMenuComponent(ModalSelectMenuComponent[snowflakes.Snowflake]):
    """A submitted user select menu with the selected user IDs."""


@attrs.define(kw_only=True, weakref_slot=False)
class ModalRoleSelectMenuComponent(ModalSelectMenuComponent[snowflakes.Snowflake]):
    """A submitted role select menu with the selected role IDs."""


@attrs.define(kw_only=True, weakref_slot=False)
class ModalMentionableSelectMenuComponent(ModalSelectMenuComponent[snowflakes.Snowflake]):
    """A submitted mentionable select menu with the selected user and role IDs."""


@attrs.define(kw_only=True, weakref_slot=False)
class ModalChannelSelectMenuComponent(ModalSelectMenuComponent[snowflakes.Snowflake]):
    """A submitted channel select menu with the selected channel IDs."""


@attrs.define(kw_only=True, weakref_slot=False)
class ModalFileUploadComponent(components.PartialComponent):
    """Files submitted through a modal."""

    custom_id: str = attrs.field()
    """The developer-defined identifier for this file upload."""

    values: typing.Sequence[snowflakes.Snowflake] = attrs.field()
    """IDs of the uploaded files in the modal interaction's resolved attachments."""


@attrs.define(kw_only=True, weakref_slot=False)
class ModalRadioGroupComponent(components.PartialComponent):
    """A submitted radio group."""

    custom_id: str = attrs.field()
    """The developer-defined identifier for this radio group."""

    value: str | None = attrs.field()
    """The selected option's value, or [`None`][] if no option was selected."""


@attrs.define(kw_only=True, weakref_slot=False)
class ModalCheckboxGroupComponent(components.PartialComponent):
    """A submitted group of checkboxes."""

    custom_id: str = attrs.field()
    """The developer-defined identifier for this checkbox group."""

    values: typing.Sequence[str] = attrs.field()
    """The values of the checked options, empty if none were checked."""


@attrs.define(kw_only=True, weakref_slot=False)
class ModalCheckboxComponent(components.PartialComponent):
    """A submitted checkbox."""

    custom_id: str = attrs.field()
    """The developer-defined identifier for this checkbox."""

    is_checked: bool = attrs.field()
    """Whether the checkbox was checked."""


@attrs.define(kw_only=True, weakref_slot=False)
class ModalColorPickerComponent(components.PartialComponent):
    """A submitted color picker."""

    custom_id: str = attrs.field()
    """The developer-defined identifier for this color picker."""

    value: colors.Color | None = attrs.field()
    """The selected color, or [`None`][] if no color was selected."""


ModalLabelComponentTypesT = (
    ModalTextInputComponent
    | ModalTextSelectMenuComponent
    | ModalUserSelectMenuComponent
    | ModalRoleSelectMenuComponent
    | ModalMentionableSelectMenuComponent
    | ModalChannelSelectMenuComponent
    | ModalFileUploadComponent
    | ModalRadioGroupComponent
    | ModalCheckboxGroupComponent
    | ModalCheckboxComponent
    | ModalColorPickerComponent
)
"""Types of inputs that a modal label can contain."""


@attrs.define(kw_only=True, weakref_slot=False)
class ModalLabelComponent(components.PartialComponent):
    """A label wrapping a single input in a submitted modal."""

    component: ModalLabelComponentTypesT = attrs.field()
    """The submitted input associated with the label."""


@attrs.define(kw_only=True, weakref_slot=False)
class ModalTextDisplayComponent(components.PartialComponent):
    """A text display in a submitted modal.

    Discord only returns the type and ID of the text display.
    """


TopLevelModalComponentTypesT = ModalLabelComponent | ModalTextDisplayComponent | components.ModalActionRowComponent
"""Types of top-level components in a submitted modal."""
