<a id="command-line"></a>

# Command Line

<a id="module-janux.cli"></a>

<a id="application"></a>

## Application

<a id="janux-cli"></a>

### janux.cli

Command-line interface for the `janux` package.

Defines commands available via `python -m janux` or `janux` if installed as a script.

<a id="commands"></a>

#### Commands

info : Display diagnostic information.
init : Initialize Janux configuration structure.

<a id="modules"></a>

#### Modules

init
: Initialize Janux configuration structure.

> **See also**
>
> `typer.Typer`
> : Library for building CLI applications: [https://typer.tiangolo.com/](https://typer.tiangolo.com/)

<a id="janux.cli.cli_info"></a>

### janux.cli.cli_info()

Display version and platform diagnostics.

<a id="janux.cli.main_callback"></a>

### janux.cli.main_callback(version=<typer.models.OptionInfo object>)

Root command for the package command-line interface.

<a id="module-janux.cli.init"></a>

<a id="init"></a>

## Init

<a id="janux-cli-init"></a>

### janux.cli.init

Initialize Janux configuration structure.

#### Commands

init
: Create the directory layout for Janux configuration, by default under
  `config/local/janux/`, or at the places given by its options.

### Notes

The root is resolved from `--root`, then from the environment variable `JANUX_ROOT`, then
from the current folder. Janux has no configuration file, so the command does not search the
ancestors of the current folder.

<a id="janux.cli.init.init"></a>

### janux.cli.init.init(root=<typer.models.OptionInfo object>, config_root=<typer.models.OptionInfo object>, janux_root=<typer.models.OptionInfo object>, subdirectory=<typer.models.OptionInfo object>)

Initialize the structure for Janux in the root folder.
