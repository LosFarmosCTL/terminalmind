This document describes how to properly set up both the self-hosted GitLab runner for CI pipelines, as well as the local development environment for the project itself.

**Table of contents:**

[[_TOC_]]

## Setup gitlab-runner

Since the HTW GitLab instance doesn't provide hosted runners, CI pipelines need to be run using a self-hosted runner on some other computer. To set this up, we can use [Docker](https://docs.docker.com/get-started/get-docker/) and spin up a container on-demand using our own PC.

After installing docker itself, we need to first create a new volume for the container to store the runner configuration:

```bash
docker volume create gitlab-runner-config
```

Then, we can start a container using the prebuilt image for gitlab-runner and passing in our volume and local docker engine (since every job triggered by a pipeline will get it's own container inside of the runner, we don't want to start an entirely new docker daemon inside of the container, when we already have one running on our system anyways):

```bash
docker run -d --name gitlab-runner --restart always \
  -v /var/run/docker.sock:/var/run/docker.sock \
  -v gitlab-runner-config:/etc/gitlab-runner \
  gitlab/gitlab-runner:latest
```

Verify that the container is running, there should be one entry started a few seconds ago:

```bash
docker container ls
```

We can stop the container, and also start it back up, to prevent it from using resources when not needed:

```bash
docker stop gitlab-runner

docker start gitlab-runner
```

Now that the runner is started inside of a container, we can configure GitLab to connect to it. [Create a new runner](https://gitlab.rz.htw-berlin.de/s0589660/wise24-25_superhirn_13/-/runners/new) in the project settings, make sure to select Linux as the operating system and check `Run untagged jobs` inside of the Tags section. Give the runner a name using the `Description` field, so that you can recognize it later on.

After clicking `Create Runner`, the setup will show a list of steps needed to register your runner with GitLab. Since those have to be taken inside of the docker container, we have to open up a shell inside of it:

```bash
docker exec -it gitlab-runner /bin/bash
```

Now we can run the `gitlab-runner register` command from the listed steps inside of that newly spawned shell. When the setup asks for the executor to use, enter `docker`, the image is pretty much irrelevant, we can just use `alpine:latest` here.

The last step of running `gitlab-runner run` is not neccessary here, since that command is what the container is running at all times anyways. But since we changed the configuration now, we'll need to restart the container itself. Run `exit` in the container shell to close it and restart:

```bash
docker restart gitlab-runner
```

Now the runner should be up and ready to pick up any CI jobs started by GitLab!

## Setup Python + Tools

### Using devcontainers

An alternative to setting everything up manually is to use a [devcontainer](https://containers.dev/overview) from VSCode. The project already includes a complete devcontainer configuration that sets up a small docker container containing a fully configured development environment, including all tools and VSCode extensions needed, making everything a one-click setup using the devcontainers [VSCode extension](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-containers)

### Manual setup

To properly work on the project itself, we'll need a few more additional things:

- [uv](https://docs.astral.sh/uv/) - A python project manager, automatically handles virtual environments and dependencies
- [basedpyright](https://docs.basedpyright.com/latest/) - A python static analysis tool, mainly for typing and LSP functionality
- [Ruff](https://docs.astral.sh/ruff/) - A python linter + formatter

To install uv, we can use their own install script, but there are also packages available on e.g. homebrew or winget:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh

# using homebrew
brew install uv

# using winget
winget install --id=astral-sh.uv -e
```

basedpyright and ruff both need to be set up inside of our editor, to get things like autocompletion, type checking and formatting working. There are 2 VSCode plugins that work really well, as well as instructions for a ton of other editors/IDEs (e.g. PyCharm, Neovim, etc.) on their respective websites:

[Ruff VSCode](https://marketplace.visualstudio.com/items?itemName=charliermarsh.ruff) | [basedpyright VSCode](https://marketplace.visualstudio.com/items?itemName=detachhead.basedpyright)

[Ruff website](https://docs.astral.sh/ruff/editors/setup/) | [basedpyright website](https://docs.basedpyright.com/latest/installation/ides/)

When using VSCode, make sure the normal pyright and pylance extensions aren't active, since basedpyright replaces those and having both at the same time could lead to conflicts or duplicate reporting. The normal `Python` and `Python Debugger` extensions should stay active.

## Running the project + tests

After everthing is set up, we can install all the dependencies needed for the project, start the program itself, or run tests (optionally with coverage reports):

```bash
# install dependencies
uv sync

# run the program
uv run terminalmind

# run tests
uv run pytest

# run tests and generate XML coverage report
uv run pytest --cov --cov-report=xml
```
