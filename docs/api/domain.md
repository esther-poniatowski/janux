<a id="domain"></a>

# Domain

<a id="module-janux.domain"></a>

<a id="connections-and-hosts"></a>

## Connections and Hosts

<a id="janux-domain"></a>

### janux.domain

Domain model for Janux.

Provides typed containers representing SSH connection concepts.

<a id="janux.domain.ConnectionSpec"></a>

### *class* janux.domain.ConnectionSpec(host, user, port=22, identity_file=None)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Specification for an SSH connection.

<a id="janux.domain.ConnectionSpec.host"></a>

#### host *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

Hostname or IP address of the remote server.

<a id="janux.domain.ConnectionSpec.user"></a>

#### user *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

Username for authentication.

<a id="janux.domain.ConnectionSpec.port"></a>

#### port *: [int](https://docs.python.org/3/builtins/functions.html#int)* *= 22*

SSH port number.

<a id="janux.domain.ConnectionSpec.identity_file"></a>

#### identity_file *: [Path](https://docs.python.org/3/library/pathlib.html#pathlib.Path) | [None](https://docs.python.org/3/builtins/constants.html#None)* *= None*

Path to the private key file, if any.

<a id="janux.domain.HostConfig"></a>

### *class* janux.domain.HostConfig(alias, connection)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Configuration for a remote host.

<a id="janux.domain.HostConfig.alias"></a>

#### alias *: [str](https://docs.python.org/3/builtins/stdtypes.html#str)*

Short label used to reference this host.

<a id="janux.domain.HostConfig.connection"></a>

#### connection *: [ConnectionSpec](#janux.domain.ConnectionSpec)*

Connection details for the host.
