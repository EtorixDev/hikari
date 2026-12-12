# Hikari Examples - A collection of examples for Hikari.
#
# To the extent possible under law, the author(s) have dedicated all copyright
# and related and neighboring rights to this software to the public domain worldwide.
# This software is distributed without any warranty.
#
# You should have received a copy of the CC0 Public Domain Dedication along with this software.
# If not, see <https://creativecommons.org/publicdomain/zero/1.0/>.
"""Create a greeting using a labeled text input and a checkbox."""

from __future__ import annotations

import os

import hikari

bot = hikari.GatewayBot(token=os.environ["BOT_TOKEN"])


@bot.listen()
async def register_command(_: hikari.StartingEvent) -> None:
    """Register the greeting command in a test guild."""
    await bot.rest.create_slash_command(
        bot.token_id, "greeting", "Preview a greeting.", guild=int(os.environ["GUILD_ID"])
    )


@bot.listen()
async def open_form(event: hikari.CommandInteractionCreateEvent) -> None:
    """Show a modal as the initial response to the command."""
    if event.interaction.command_name != "greeting":
        return

    await event.interaction.create_modal_response(
        "Preview a Greeting",
        "greeting",
        components=[
            hikari.impl.LabelComponentBuilder(
                label="Name", component=hikari.impl.TextInputBuilder(custom_id="name", max_length=80)
            ),
            hikari.impl.LabelComponentBuilder(
                label="Add a waving hand", component=hikari.impl.CheckboxBuilder(custom_id="wave")
            ),
        ],
    )


@bot.listen()
async def preview_greeting(event: hikari.ModalInteractionCreateEvent) -> None:
    """Read inputs by custom ID and respond privately to the submission."""
    interaction = event.interaction
    if interaction.custom_id != "greeting":
        return

    name = interaction.get_input("name")
    wave = interaction.get_input("wave")
    if isinstance(name, hikari.ModalTextInputComponent) and isinstance(wave, hikari.ModalCheckboxComponent):
        greeting = f"Hello, {name.value}!"
        if wave.is_checked:
            greeting += " 👋"
    else:
        greeting = "Please run /greeting again to open a new form."

    await interaction.create_initial_response(
        hikari.ResponseType.MESSAGE_CREATE, greeting, flags=hikari.MessageFlag.EPHEMERAL
    )


bot.run()
