<a id="initialization"></a>

# Initialization

<a id="module-janux.initialization.setup"></a>

<a id="setup"></a>

## Setup

<a id="janux-initialization-setup"></a>

### janux.initialization.setup

Setup routines for initializing the Janux configuration structure.

<a id="janux.initialization.setup.JanuxConfigLayout"></a>

### *class* janux.initialization.setup.JanuxConfigLayout(config_root='config/local', janux_root='janux', subdirectories=('hosts', 'credentials', 'profiles'))

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Declarative description of the Janux config tree.

The default root, `config/local`, is the folder that a project repository ignores for the
settings of one machine, since hosts, credentials and connection profiles depend on the machine.

<a id="janux.initialization.setup.JanuxConfigLayout.config_root"></a>

#### config_root *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)* *= 'config/local'*

<a id="janux.initialization.setup.JanuxConfigLayout.janux_root"></a>

#### janux_root *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)* *= 'janux'*

<a id="janux.initialization.setup.JanuxConfigLayout.subdirectories"></a>

#### subdirectories *: [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[str](https://docs.python.org/3/builtins/stdtypes.html#str), ...]* *= ('hosts', 'credentials', 'profiles')*

<a id="janux.initialization.setup.JanuxConfigLayout.root_path"></a>

#### root_path(destination)

Locate the root of the Janux tree under a destination.

* **Parameters:**
  **destination** (*Path*) – Folder under which the tree is created.
* **Returns:**
  janux_root inside config_root, inside destination.
* **Return type:**
  Path

<a id="janux.initialization.setup.JanuxConfigLayout.child_paths"></a>

#### child_paths(destination)

Locate each declared subdirectory of the Janux tree under a destination.

* **Parameters:**
  **destination** (*Path*) – Folder under which the tree is created.
* **Returns:**
  One path per entry of subdirectories, in the declared order.
* **Return type:**
  [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[Path, …]

<a id="janux.initialization.setup.JanuxInitRequest"></a>

### *class* janux.initialization.setup.JanuxInitRequest(destination, layout=JanuxConfigLayout(config_root='config/local', janux_root='janux', subdirectories=('hosts', 'credentials', 'profiles')))

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Validated input model for the init workflow.

<a id="janux.initialization.setup.JanuxInitRequest.destination"></a>

#### destination *: [Path](https://docs.python.org/3/library/pathlib.html#pathlib.Path)*

<a id="janux.initialization.setup.JanuxInitRequest.layout"></a>

#### layout *: [JanuxConfigLayout](#janux.initialization.setup.JanuxConfigLayout)* *= JanuxConfigLayout(config_root='config/local', janux_root='janux', subdirectories=('hosts', 'credentials', 'profiles'))*

<a id="janux.initialization.setup.JanuxInitRequest.config_root"></a>

#### *property* config_root *: [Path](https://docs.python.org/3/library/pathlib.html#pathlib.Path)*

Root of the Janux tree that the request creates, under its destination.

<a id="janux.initialization.setup.create_config_structure"></a>

### janux.initialization.setup.create_config_structure(destination)

Create a basic Janux configuration directory structure.

Creates a `config/local/janux/` tree under *destination*, by default, with placeholder
sub-directories for hosts, credentials, and profiles. A request carrying another
[`JanuxConfigLayout`](#janux.initialization.setup.JanuxConfigLayout) creates the tree that its layout declares.

* **Parameters:**
  **destination** (*Path* *|* [*JanuxInitRequest*](#janux.initialization.setup.JanuxInitRequest)) – Root directory or validated init request under which the configuration
  tree is created.
* **Raises:**
  [**FileExistsError**](https://docs.python.org/3/builtins/exceptions.html#FileExistsError) – If a file occupies the place of a folder of the tree. The function creates folders
      only, so it never overwrites or deletes a file, and it creates nothing in that case.
