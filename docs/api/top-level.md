<a id="top-level"></a>

# Top-level

Package entry point and modules outside any subpackage.

<a id="janux"></a>

## janux

<a id="janux.info"></a>

### janux.info()

Format diagnostic information on package and platform.

<a id="module-janux.errors"></a>

<a id="errors"></a>

## Errors

<a id="janux-errors"></a>

### janux.errors

Exception hierarchy for the Janux package.

All Janux-specific exceptions inherit from [`JanuxError`](#janux.errors.JanuxError), enabling
callers to catch `JanuxError` for broad handling or individual subtypes
for fine-grained control.

<a id="janux.errors.JanuxError"></a>

### *exception* janux.errors.JanuxError

Bases: [`Exception`](https://docs.python.org/3/builtins/exceptions.html#Exception)

Base exception for all Janux errors.

<a id="janux.errors.ConnectionError"></a>

### *exception* janux.errors.ConnectionError

Bases: [`JanuxError`](#janux.errors.JanuxError)

Raised when an SSH connection cannot be established.

<a id="janux.errors.ConfigurationError"></a>

### *exception* janux.errors.ConfigurationError

Bases: [`JanuxError`](#janux.errors.JanuxError)

Raised when configuration is invalid or missing.

<a id="janux.errors.AuthenticationError"></a>

### *exception* janux.errors.AuthenticationError

Bases: [`JanuxError`](#janux.errors.JanuxError)

Raised when authentication with a remote host fails.
