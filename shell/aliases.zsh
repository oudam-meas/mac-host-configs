alias af='alias-finder'
alias vim=nvim
alias watch='watch '
# alias cat='bat --paging=never'
alias ide='idea -e'
alias k9='k9s'
alias tm='tmux'
alias cl='clear'
alias lc='colorls -lA --sd'
alias da='direnv allow .'
alias ez='exec zsh'
alias asdfi='asdf install .'
alias ssm='aws ssm start-session --target'

# alias preview="fzf --preview 'bat --color=always --style=numbers --line-range=:500 {}'"

alias eal='vim ~/.aliases.zsh'
alias erc='vim ~/.zshrc'
alias evimrc="vim ~/.dotfiles/.config/nvim/init.vim"
alias eerc="vim ~/.dotfiles/.export_vars.zsh"
alias egitignore='nvim ~/.gitignore_global'
alias egit='nvim ~/.gitconfig'
alias grep='grep --color'

alias vfz='vim $(fzf)'

alias show_inet="ifconfig | grep 'inet ' | grep -v 'inet 127'"
alias inet="show_inet && show_inet | pbcopy"
alias ctags="`brew --prefix`/bin/ctags"

# Project
alias mi="make init"
alias mp="make plan"
alias map="make apply"

alias k='kubectl'
alias x="kubectx"
alias n="kubens"

alias ji="jira"

alias flushdns="sudo dscacheutil -flushcache; sudo killall -HUP mDNSResponder"


# Programming
alias tfmt="terraform fmt"
alias go="grc go"

alias wave='kubectl port-forward -n weave "$(kubectl get -n weave pod --selector=weave-scope-component=app -o jsonpath='{.items..metadata.name}')" 4040'

alias scrcpy_connect='adb connect 192.168.1.149:5555'
alias rn_cc='watchman watch-del-all && rm -rf $TMPDIR/react-* && npm start -- --reset-cache'
alias ydl='youtube-dl'
alias v='vagrant'
alias doc_tmux="open https://github.com/gpakosz/.tmux"

# AWS cli
alias aws_set_profile="asp"
alias aws_config_profile="acp"
alias aws_get_profile="agp"
alias aws_get_profiles="aws_profiles"

# Python
alias pytest="python -m pytest"


alias ep10k="vim ~/.p10k.zsh"

# Machine-only aliases go in ~/.zshrc.local, not here.
