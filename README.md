# registry

The catalog of [W4VE](https://github.com/CodeW4VE/w4ve): what a technical Minecraft server can
install, where each piece comes from, and which pieces are incompatible.

The `w4ve` command line downloads `index.json` from this repository, and
[docs.w4ve.xyz](https://docs.w4ve.xyz/pieces/) is built from it.

```
pieces.toml   written by hand, commented, the source of truth
build.py      asks GitHub, Modrinth and PyPI what is actually published
index.json    generated, never edited by hand
```

The published index lives at:

```
https://raw.githubusercontent.com/CodeW4VE/registry/main/index.json
```

## What is in it

More than 70 pieces and three profiles, taken from the `mods/` and `plugins/` folders of
servers in use. Dependencies come from Modrinth.

- **Own pieces**: the mods and plugins under CodeW4VE.
- **Forks**, tagged `<upstream-version>-w4ve.N` so the origin
  of each version is clear.
- **External** pieces, such as Fabric API and Carpet. The catalog points at
  their releases and does not host their files.

The three profiles are `technical-survival`, `technical-client` and `minewave`.

## Adding a piece

Edit `pieces.toml`, then:

```sh
python3 build.py --offline   # validate the file, touch nothing
python3 build.py             # fetch releases and write index.json
```

Standard library only, Python 3.9 or newer. A GitHub token in `GH_TOKEN` or
`GITHUB_TOKEN` lifts the 60 requests per hour limit; without one it still
works, but slowly.

Both `pieces.toml` and `index.json` go in the same commit. CI runs
`build.py --check` and fails if the index does not match what the sources say.

### Common mistakes

**Only filter by Minecraft version what actually depends on Minecraft.**
Reading version numbers out of a file name says that `PrimeBackup-v1.13.1.pyz`
is for Minecraft 1.13. It is a plugin and has no Minecraft version.

**A release is identified by its version *and* its Minecraft versions.**
Some mods publish the same version number once per Minecraft release: Server
Waypoint has three separate 3.0.3 builds. Using the number alone
would hide the build for 1.21.

## The other scripts

- `apply_github.py` pushes topics, descriptions, homepage and license to the
  repositories from what the catalog says. Dry run by default, and additive:
  it never removes a topic somebody set by hand.
- `render_profile.py` renders the organisation profile page from the catalog,
  so the front page cannot drift from what is really published.

## License

[MIT](LICENSE)
