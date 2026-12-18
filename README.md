# DevOps Engineer — Zero to Hero

> **[Open the English interactive course](Learn.html)**
> Download the HTML file and open it in your browser. Each of the 32 chapters has three checked steps. Progress stays in this browser when local storage is available. The original course is documented below.

Local-first interactive learning platform (ภาษาไทย / English technical terms). 5 levels, 32 lessons, 64 practical steps and 64 multiple-choice questions. This is a practical starting curriculum, not a professional certification or a guarantee of production expertise.

## Quick start — v1.1 (one-click Windows launcher)

**Windows:** Extract the entire ZIP, then double-click `Start.bat`. If Python 3.10+ is available, the course opens in your default browser automatically. Otherwise the launcher offers to install Python 3.14 via WinGet; accept only if desired. If WinGet is unavailable or fails, use the official Python download page. Keep the console open while studying; press Ctrl+C or close it to stop. No pip packages, external database, account or Docker required for the course itself.

**Optional Foundation labs:** `Setup-Labs.bat` checks Ubuntu WSL and installs the basic Linux packages with your consent. If WSL is not ready, it opens the official installation instructions (administrator permission/restart and first Ubuntu user setup may be required). It prepares a separate lab copy in `~/devops-zero-to-hero` without overwriting an existing copy; the course progress remains in the original Windows course folder. Run Linux lab commands in the Ubuntu terminal from that Linux folder. Advanced tools remain on-demand installations as described below.

**Linux / macOS / WSL:** With Python 3.10+ installed, run `bash start.sh`. On WSL, open the printed URL manually in the Windows browser if browser launch is unavailable.

**Manual fallback:** `py -3 app.py` (Windows) or `python3 app.py` (Linux/macOS). Open http://127.0.0.1:8765. The launchers choose a free port if the default is already occupied and print the actual URL. The runner listens only on loopback; it is not a hosted multi-user application. Do not expose it publicly.

**Upgrade from v1.0:** Stop the old app, then extract v1.1 over the existing project or copy the old `data/progress.sqlite3` into the new project before starting. Back up the old DB first. The schema and curriculum IDs have not changed. Never commit progress data to GitHub.

## Windows lab setup (recommended: WSL2 Ubuntu)

Run the course on Windows or inside WSL. For Linux-oriented Lab commands, use an Ubuntu WSL terminal, not PowerShell. In an administrator PowerShell, if WSL is not installed:

```powershell
wsl --install -d Ubuntu
```

Restart if requested, open Ubuntu, and install the initial tools:

```bash
sudo apt update
sudo apt install -y python3 python3-venv git curl ca-certificates dnsutils
```

For steps using `python`, create a virtual environment once in the repository (or use `python3` in commands):

```bash
python3 -m venv .venv
source .venv/bin/activate
```

For Linux permission exercises keep the repository in the WSL Linux filesystem (`~/devops-zero-to-hero`), not under `/mnt/c`, because Windows-mounted files can have different permission behavior. If running the web app from WSL, Windows browsers generally reach it via localhost; if localhost forwarding is unavailable, run the course with Windows Python and use the WSL copy for labs. Keep the desired progress database with the web app copy.

Install later tools only when needed:

| Tool | Official setup |
|---|---|
| WSL | https://learn.microsoft.com/windows/wsl/install |
| Docker Desktop (WSL integration) / Docker Engine | https://docs.docker.com/get-started/get-docker/ |
| Jenkins (Linux agent with Python) | https://www.jenkins.io/doc/book/installing/ |
| GitHub Actions (your own GitHub repository) | https://docs.github.com/en/actions |
| kubectl | https://kubernetes.io/docs/tasks/tools/ |
| kind | https://kind.sigs.k8s.io/docs/user/quick-start/ |
| Helm | https://helm.sh/docs/intro/install/ |
| Terraform / OpenTofu | https://developer.hashicorp.com/terraform/install / https://opentofu.org/docs/intro/install/ |
| Ansible (WSL/Linux) | https://docs.ansible.com/ansible/latest/installation_guide/intro_installation.html |
| Argo CD | https://argo-cd.readthedocs.io/en/stable/getting_started/ |
| Trivy | https://trivy.dev/latest/docs/installation/ |

For Docker Desktop, enable WSL integration for Ubuntu in Settings and verify `docker version` and `docker compose version` from WSL. Use only one Docker installation for this course. Allocate resources according to your machine: 8 GB RAM for lighter exercises, 16 GB recommended for Kubernetes + monitoring; stop other stacks when resources are limited. First image pulls and external tools require internet. Cloud lesson is a design exercise without provisioning or billing. GitHub and Docker service terms/limits may apply.

## How to learn

1. Select a lesson from the sidebar. Every lesson includes theory, tools, objective and reference.
2. Read one step, run the commands in a separate terminal (start each step at the repository root unless the lesson says otherwise). Lines beginning `#` are instructions/comments. For interactive servers, open another terminal as directed and stop with Ctrl+C when finished.
3. Compare your output to Expected. Complete any requested edits and record evidence (terminal result, file content excerpt or design decision) without passwords/tokens. Select the confirmation checkbox and answer the question.
4. A correct quiz answer unlocks the next step in that lesson. Wrong answers can be retried. Lessons can be selected independently for revision; advanced labs have prerequisites from earlier lessons.
5. Continue to Capstone and collect the completed templates and evidence in `workspace/` for your portfolio.

**Verification:** Quiz grading, attempt counts, step unlocking and persistent progress are automated. Lab evidence is self-verified: the app does not execute shell commands, inspect Docker/Kubernetes state, or validate the authenticity of submitted output. Design exercises use self-assessment rubrics. The course does not contain automatic graders for external tools.

## Progress and backup

The app writes `data/progress.sqlite3` automatically. It stores step status, attempts, latest evidence and UTC update timestamp. Restarting the app resumes at the first incomplete lesson/step. Use **Export progress** to save a readable JSON snapshot (export only, not import). To migrate or restore progress, stop both app instances and copy `data/progress.sqlite3` to the same path in the new installation. Do not commit `data/` or `workspace/`; they can include sensitive evidence. If you need a fresh start, stop the app, back up the DB, then remove or rename it. The next startup creates a new database. Single local learner only.

## Put the repository on GitHub

This ZIP is GitHub-ready, but it is not published to any remote yet. Create a new **empty** repository named `devops-zero-to-hero` under your own account. From the extracted directory:

```bash
git init -b main
git add .
git commit -m "Initial DevOps learning platform"
git remote add origin https://github.com/YOUR_USERNAME/devops-zero-to-hero.git
git push -u origin main
```

Replace `YOUR_USERNAME`, authenticate using GitHub's supported HTTPS/SSH flow, and configure `git config user.name` and `git config user.email` if needed. Choose public only if you intend others to read it; a private repository needs credentials in Argo CD. To install on another computer after publishing:

```bash
git clone https://github.com/YOUR_USERNAME/devops-zero-to-hero.git
cd devops-zero-to-hero
python3 app.py
```

On Windows double-click `Start.bat` after cloning. Progress is not synced through GitHub intentionally; copy the SQLite file separately.

## Lab dependency and safety

- Foundation labs use repository-local sandbox files. Git exercise creates a separate repo in `workspace/git-lab`; use a fresh directory to repeat initial Git history exercises.
- Start the sample service with `cd labs/service && python app.py` in a separate terminal for Bash/HTTP/Robot labs. Stop it afterward. Compose uses ports 18000, 19090, 13000; the proxy lab uses 18080. Avoid running stacks and port-forward with conflicting ports.
- Kubernetes labs depend on lesson 14 and the `devops-lab` kind cluster. Always use `--context kind-devops-lab` (Helm: `--kube-context`). Never run fault injection against production. Keep cluster until all dependent labs are done. Argo CD requires your own accessible Git repo and installation into this cluster.
- Grafana `admin/admin` is a local demo only; change it when prompted. Never use these credentials in production. Images are example tags, not immutable digests; evaluate and update versions and pin by digest/SHA for real projects. No real credentials provided.
- Terraform lab uses built-in `terraform_data`, no billable cloud resources. Ansible writes `labs/ansible/generated.conf` only. The cloud, canary routing and platform design lessons intentionally avoid provisioning those external systems.
- Cleanup (after the relevant labs):

```bash
docker compose -f labs/compose.yaml down
docker compose -f labs/proxy/compose.yaml down
kind delete cluster --name devops-lab
```

## Repository layout

```text
app.py                       local HTTP server and SQLite API
course/curriculum.json        lessons, steps and quiz answer key
course/build_content.py       editable curriculum generator
web/                          responsive browser UI
labs/service/                 sample HTTP API, tests, Dockerfile, Jenkinsfile, Robot
labs/scripts/                 shell health check and SLO calculation
labs/compose.yaml             monitoring stack
labs/proxy/                   reverse proxy exercise
labs/k8s/                     Kubernetes workloads and RBAC
labs/helm/                    Helm chart
labs/terraform/               local-only IaC
labs/ansible/                 local configuration exercise
labs/gitops/                  Argo CD application and manifests
labs/monitoring/              Prometheus alerts and Grafana provisioning
labs/design/                  Cloud/SRE/DR-related and Capstone templates
.github/workflows/ci.yml      GitHub Actions pipeline
 tests/                       progress and quiz unit tests
```

## Development / validation

```bash
python course/build_content.py
python -m unittest discover -s tests -v
(cd labs/service && python -m unittest discover -v)
```

Content generation overwrites `curriculum.json`; edit `build_content.py` when extending. Keep existing lesson IDs and step indexes stable to preserve progress. The course is intended for self-study. External-tool labs require the corresponding tool versions and have not all been executed in the packaging environment. No claim of production readiness is made.
