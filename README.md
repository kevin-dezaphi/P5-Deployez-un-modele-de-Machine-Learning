# P5-Deployez-un-modele-de-Machine-Learning

## Description

## Installation

### Prérequis

Gestionnaire de projet et package UV

#### Mac et Linux

Utiliser `curl` pour télécharger le script et l'éxécuter avec `sh`
`curl -LsSf https://astral.sh/uv/install.sh | sh`

Si vous n'avez pas `curl` vous pouvez utiliser `wget`
`wget -qO- https://astral.sh/uv/install.sh | sh`

Vous pouvez spécifier une version partilière en l'incluant dans l'URL
`curl -LsSf https://astral.sh/uv/0.13.12/install.sh | sh`

#### Windows

Utiliser `irm` pour télécharger le script et l'éxécuter avec `iex`
`powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"`

Vous pouvez spécifier une version partilière en l'incluant dans l'URL
`powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/0.13.12/install.ps1 | iex"`

### Installation de l'environnement

Pour installer les packets nécessaire au projet faites ces deux commandes
`uv venv`
`uv lock`