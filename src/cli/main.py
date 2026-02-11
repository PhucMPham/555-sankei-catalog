"""Sankei 555 Parts Catalog CLI - Main entry point.

Usage:
    sankei vin-lookup <VIN>     - Lookup compatible 555 parts by VIN
    sankei oem-search <OEM>     - Find 555 equivalent for OEM number
    sankei 555-search <PART>    - Show OEM numbers for 555 part
    sankei --help               - Show help
"""

import typer

# Create main Typer app
app = typer.Typer(
    name="sankei",
    help="555 Sankei to ToyoDIY parts cross-reference CLI",
    add_completion=False,
    no_args_is_help=True,
)


@app.command("vin-lookup")
def vin_lookup(vin: str) -> None:
    """Lookup compatible 555 parts by vehicle VIN number."""
    # TODO: Implement VIN lookup via ToyoDIY API
    raise NotImplementedError("VIN lookup not yet implemented")


@app.command("oem-search")
def oem_search(oem_number: str) -> None:
    """Find 555 equivalent part for a Toyota OEM part number."""
    # TODO: Implement OEM to 555 cross-reference lookup
    raise NotImplementedError("OEM search not yet implemented")


@app.command("555-search")
def part_search(part_number: str) -> None:
    """Show OEM numbers and vehicle compatibility for a 555 part number."""
    # TODO: Implement 555 part lookup
    raise NotImplementedError("555 search not yet implemented")


@app.command("version")
def version() -> None:
    """Show CLI version."""
    typer.echo("sankei-catalog v0.1.0")


if __name__ == "__main__":
    app()
