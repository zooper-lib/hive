# shoebox

Sorts photos into folders by the date they were taken.

```
shoebox sort ~/Import ~/Pictures
```

moves every photo in `~/Import` to `~/Pictures/<year>/<year>-<month>-<day>/`, by the date in its EXIF data, or by the file's date where there is none. Files it cannot read are left where they are.

## Install

```
pip install shoebox
```

shoebox runs on Linux, macOS and Windows with Python 3.9 or later. It uses only Python's standard library and has no dependencies, so it installs wherever Python does.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md).
