# -196

Run Windows apps and games on an Apple silicon Mac. -196 (technical name `minus196`) is a small
Mac app and command-line tool that manages Wine "bottles": separate little Windows installs
that your programs live in.

-196 is meant for anyone with an Apple silicon Mac. It is still early: so far it has been
tried on one Mac (see below), so reports from other machines are welcome.

Not affiliated with or endorsed by CodeWeavers, Apple, Valve or the Wine project. CrossOver is
a trademark of CodeWeavers.

## Getting it

1. Download `minus196.dmg` from the [latest release](https://github.com/primeyeat/minus196/releases),
   open it, and drag `-196` onto the Applications folder next to it.
2. Open it. The app is not signed with an Apple developer certificate, so macOS warns the
   first time: open System Settings, go to Privacy & Security, and choose "Open Anyway".
3. Click "Download and Set Up". The app fetches its Windows engine (about 290 MB, about 1.4 GB
   unpacked) from this repository's releases, checks it against a built-in checksum, and
   unpacks it. This happens once.
4. Optional, for DirectX 12 games and DLSS: choose File > Add Apple's Graphics and follow the
   three steps. Apple's part has to be downloaded by you, with your own Apple Account.

Needs an Apple silicon Mac with macOS 14 or later, and Rosetta (macOS offers to install it).

## What it does

- Creates, duplicates and deletes bottles, each with its own Windows version and settings.
- Runs a program in a bottle and keeps a log for each run.
- Picks a graphics layer per bottle: Apple's D3DMetal (DirectX 11 and 12), DXMT (DirectX 10/11),
  DXVK, or Wine's own.
- Finds the programs installed in a bottle and shows them as tiles with their own icons.
- Fetches the installers of game stores (Steam, Epic Games, GOG Galaxy, Battle.net, EA app,
  Ubisoft Connect) from their makers and starts them in a bottle.
- Tells you when a newer -196 or a newer engine has been released.
- Help > Report a Problem saves a file with your Mac model, settings and recent logs (account
  name removed) to attach when asking for help.
- Per-program rules (graphics layer, environment variables, DLL overrides, extra arguments).

## What has been tried

[Browse the compatibility table](compatibility/reports.csv) · [Share your results](compatibility/README.md)

On a MacBook Air (M5) running macOS 27, Steam installed and signed in, The Binding of
Isaac ran, Hollow Knight held 60 fps with DXMT, and Control ran with D3DMetal. The
table includes the settings and frame rates. Results on other Macs are welcome,
especially controller tests, sound checks and comparisons between graphics layers.

The installers of Epic Games, GOG Galaxy, Battle.net, EA app and Ubisoft Connect open their
setup window; whether each store then installs, signs in and runs games has not been tried.

The engine includes SDL for game controllers (it loads, but no controller has been tried),
GStreamer for video (a test program decodes an H.264 file through Media Foundation; no game's
videos have been checked), and Wine Mono and Wine Gecko for .NET and web views.

Not tested or not done yet: sound, long play sessions, winetricks, and
`engine/build-engine.sh` as one uninterrupted run (the engine was built step by step).

## What is in this repository, and what is not

In it: the Swift source for the app and the command-line tool, the scripts that build the
engine, two small patches to Wine, and a small start-up hook.

Not in it, and you have to get them yourself:

- **Wine.** The engine is built from the source CodeWeavers publishes under the LGPL
  (`crossover-sources-26.3.0.tar.gz` from their source page). The source tree here holds no
  built Wine; a built engine is attached to the releases, and the app downloads that. Its
  source is the CodeWeavers archive plus `engine/patches/`, built by the scripts in `engine/`;
  the licence texts are inside the archive under `LICENSES/`.
- **Apple's D3DMetal.** It comes from Apple's Game Porting Toolkit, which you download with your
  own Apple account under Apple's licence. `engine/install-gptk.sh` installs it from the disk
  image you downloaded. Without it you still have DXMT, DXVK and Wine's own graphics.
- **DXMT, DXVK, MoltenVK, SDL, GStreamer, Wine Mono, Wine Gecko.** Built or downloaded from their own projects by the
  scripts in `engine/`; built copies are in the same release archive.

The project must not be pointed at the Wine inside an installed CrossOver.app; build the
engine from source instead.

## Building it yourself

You only need this if you want to change -196 or build the engine yourself. Needs Xcode, Rosetta, and Homebrew with `bison`, `pkg-config`, `mingw-w64`, `meson` and `ninja`.

The app and the tool:

    swift build
    swift test
    ./make-app.sh              # makes build/-196.app

The engine (unpack the CodeWeavers source first; pass the path of its `sources` folder, or set
`SRC`):

    engine/build-freetype.sh <sources>
    engine/build-gnutls.sh
    engine/build-moltenvk.sh
    engine/build-sdl.sh
    engine/install-gstreamer.sh
    engine/build-engine.sh <sources>
    engine/build-compat-hook.sh
    engine/build-dxvk.sh
    engine/build-dxmt.sh
    engine/install-mono.sh
    engine/install-gecko.sh
    engine/install-gptk.sh <Game Porting Toolkit .dmg>     # optional

Read each script before running it: they were written for one machine and say at the top what
they expect. `build-engine.sh` applies `engine/patches/` to the Wine source before building;
`build-llvm15.sh` is a helper for the DXMT build.

Then tell -196 where the engine is:

    .build/debug/minus196 engine add engine/dist/cx-26.3
    .build/debug/minus196 doctor

`engine/package-engine.sh` packs the built engine, DXMT and DXVK into the archive the app
downloads. It makes the copy run from any folder and blanks the build folder's path out of
the built files.

## Command line

    minus196 doctor
    minus196 setup [--archive FILE]              download and install the engine
    minus196 graphics add <toolkit.dmg>          install Apple's D3DMetal from your download
    minus196 report [bottle]                     print a problem report
    minus196 update                              is there a newer -196?
    minus196 engine list | add <path> [--name NAME] | default <name>
    minus196 bottle list | info <name> | delete <name> | duplicate <name> <new-name>
    minus196 bottle create <name> [--arch win64|win32] [--winver win10] [--backend auto|d3dmetal|dxmt|dxvk|wined3d]
    minus196 bottle set <name> key=value...      keys: backend msync winver engine env.NAME dll.NAME
    minus196 run <bottle> <program> [--cwd DIR] [--wait] [--debug CHANNELS] [--dry-run] [-- args...]
    minus196 kill <bottle> [--force]
    minus196 env <bottle>

## Where things are kept

Everything lives in `~/Library/Application Support/minus196` (set `MINUS196_HOME` to change it):

    engines/<name>            a Wine install
    backends/gptk|dxmt|dxvk   graphics layers
    bottles/<name>/           bottle.json, prefix/ (a plain Wine prefix), logs/
    rules.json                per-program rules
    settings.json             default engine

## Safety notes

- **A bottle is not a sandbox.** Windows programs run as you and can read and change your
  files: every bottle has a `Z:` drive (the whole Mac) and a `Y:` drive (your home folder).
  Only run programs you trust.
- A `bottle.json` or `rules.json` from someone else can change how programs are started.
  Treat them like programs: don't use ones you don't trust.
- The app uses the network for three things: the engine download from this repository's
  releases (over HTTPS, checked against a SHA-256 checksum built into the app); a look at
  this repository's public release list when the app starts, to see whether a newer version
  exists (switch it off in the -196 menu; nothing about you or your Mac is sent); and the
  game store buttons, which download that store's installer from its maker's server and run
  it. Store installers are not checked against a checksum, since their makers change them
  at will. There is no telemetry.
- Apple's graphics files are only installed if they carry Apple's own code signature.
- The build scripts download source code and packages. LLVM, SDL, GStreamer, Wine Mono and
  Wine Gecko are checked against recorded checksums; DXMT is fetched by its release tag, and the nettle, Vulkan-Headers and cereal
  archives are ones you fetch yourself and are not checked.
- For Steam's built-in browser the engine adds `--in-process-gpu`, which removes one layer of
  that browser's own process separation. Without it Steam's windows stay blank.
- Each run's log keeps the full command line. Logs are in the bottle's `logs` folder and are
  never deleted automatically.

## Licence

See `LICENSE`. The files in `engine/patches/` change Wine and carry Wine's licence, the GNU
LGPL version 2.1 or later.
