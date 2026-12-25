# Installation instructions

1. Install [Homebrew](https://brew.sh/), the package manager for macOS.
2. Clone this repo and run the installer:
```bash
git clone https://github.com/adilansari/dot_files.git ~/onebox/dot_files
~/onebox/dot_files/install.sh
```
3. Install [nvchad](https://nvchad.com/docs/quickstart/install), then run `dots sync` to link the nvim files.
4. Open tmux and press `Ctrl-a`, then `I`, to install the tmux plugins. The CPU, RAM and weather parts of the status bar stay empty without them.
5. For the GitHub dashboard, run `gh extension install dlvhdr/gh-dash`.
6. Change the terminal theme to material-shell:
	- Terminal -> Preferences -> Profiles
	- Expand the Settings icon at the bottom of list of themes in left sidebar
	- Import the `osx/materialshell-dark.terminal` theme and set as Default.
    - Change font to **Jetbrains Mono Nerd Font**, size: 16
	- Restart terminal

## What the installer does

The first run asks two questions and saves the answers in `~/.config/dotfiles/profile`:

| Question | Choices | Controls |
|---|---|---|
| Profile | `personal`, `work` | `packages/Brewfile` is always installed. The `personal` profile adds `Brewfile.personal`. Work packages live in the overlay, not in this repo. The profile also picks the matching files in `zsh/profiles` and `git/profiles`. |
| Private overlay | a folder path, a git URL, or empty | Machine-specific config that does not belong in this repo |

Then it installs the Homebrew packages, clones oh-my-zsh and tpm if they are missing, and links the config files into your home folder. Files that were already there are moved to `~/.local/state/dotfiles/backup/`.

Two things are changed in place instead of linked. The Claude Code comment hooks are added to `~/.claude/settings.json`, and this repo gets its own commit email and git hooks path.

To skip the questions, for example on a server:
```bash
PROFILE=personal OVERLAY= ~/onebox/dot_files/install.sh
```

## Daily use

| Command | What it does |
|---|---|
| `dots status` | Git status of this repo and the overlay |
| `dots sync` | Pull, then run the installer again |
| `dots doctor` | List links that are missing, broken, or were replaced. It does not check packages or cloned tools. |
| `dots links` | Show everything the installer manages (links, package lists, cloned tools, patched files) and where each comes from. Also lists overlay files that nothing uses. |

## Private overlay

An overlay is a folder with its own `install.sh`, which must be executable (`chmod +x install.sh`). It keeps machine-specific config out of this repo. It can add files at these points:

| Tool | Overlay file |
|---|---|
| zsh | `~/.config/zsh/conf.d/*.zsh` |
| git | `~/.config/git/local.gitconfig` |
| tmux | `~/.config/tmux/local.conf` (set `@tickers` here to show your own tickers) |
| tmuxinator | `~/.tmuxinator/<name>.yml` |
| gh-dash | `~/.config/gh-dash/config.yml` |
| Claude Code | `~/.claude/rules/*.md`, `~/.claude/skills/<name>` |

A minimal overlay `install.sh`:
```bash
#!/usr/bin/env bash
set -euo pipefail
here=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
source "$DOTFILES_DIR/lib/link.sh"
link "$here/zsh/overlay.zsh" "$HOME/.config/zsh/conf.d/50-overlay.zsh"
```


# tmux + zsh = awesomeness

![powertools](https://raw.github.com/adilansari/.dot_files/master/screengrabs/terminal.png)

# Vim

### What it looks like now?
![Terminal mode (_No GUI_)](https://raw.github.com/adilansari/.dot_files/master/screengrabs/vimrc.png)

# Other installations

----------------

| Emoji | What | Description |
|:---:|:---:|---|
| :speaker: | [oh-my-zsh](https://github.com/ohmyzsh/ohmyzsh) | **Shell** works best |
| :elephant: | [httpie](https://httpie.org/) | beautiful **CuRL** replacement with goodies  |
| :roller_coaster: | [zoxide](https://github.com/ajeetdsouza/zoxide) | **cd** command but fast |
| :snake: | [nerd fonts](https://www.nerdfonts.com/) | beautiful **fontfaces** for source code |
| :recycle: | [github dashboard](https://github.com/dlvhdr/gh-dash) | GitHub dashboard **on your terminal** |
| :file_folder: | [yazi](https://yazi-rs.github.io/) | **Terminal file manager** with vim-like keybindings |

[curated list of awesome CLIs](https://dlvhdr.me/posts/cli-tools)

# License

MIT, see [LICENSE.md](LICENSE.md).
