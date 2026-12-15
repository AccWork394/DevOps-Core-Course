# Lab 4 — Infrastructure as Code (Terraform & Pulumi)

## 1. Provider & Target
- **Target:** Local Docker container stand-in (`ubuntu:24.04` image, `bridge` network, `172.17.0.2` container IP) via `kreuzwerker/docker` (`~> 3.0` / `v3.9.0` in Terraform; `pulumi-docker` `4.11.2` in Pulumi) on Windows / Docker Engine `29.8.0`.
- **Region / Instance Size:** Local Docker daemon (`local` environment identifier; `ubuntu:24.04` container).
- **Cost Note:** `$0` (runs locally against Docker Desktop with no cloud billing).

## 2. Terraform Implementation
- **Version & Layout:** Terraform `v1.17.3` (`required_version = ">= 1.15.0"`), with `terraform/main.tf`, `terraform/variables.tf`, `terraform/outputs.tf`, `terraform/.gitignore`, `terraform/.tflint.hcl`, and committed `terraform/.terraform.lock.hcl`.
- **State Management (3 Sentences):** `terraform.tfstate` maps logical HCL resources to real external IDs and attributes, and can contain sensitive tokens or internal identifiers that must never be committed to Git. Local state without locking fails when two engineers run concurrent applies because simultaneous writes can corrupt JSON state and cause conflicting infrastructure mutations. `.terraform.lock.hcl` records exact provider versions and cryptographic checksums so `terraform init` resolves consistent provider builds across machines, whereas `terraform.tfstate` tracks live instance state and is excluded from version control.

### Sanitized `terraform plan` & `apply` Summary
```text
Plan: 2 to add, 0 to change, 0 to destroy.
...
Apply complete! Resources: 2 added, 0 changed, 0 destroyed.

Outputs:

public_ip = "172.17.0.2"
ssh_command = "docker exec -it lab4-web sh"
terraform state list
Plaintext
docker_container.web
docker_image.lab4_base
First-Boot Log & Hostname Proof (docker exec stand-in)
Plaintext
hello from a135e56095a8
a135e56095a8
3. Pulumi Implementation
Language & Version: Python (3.12) with Pulumi CLI v3.280.0, pulumi SDK 3.280.0, and pulumi-docker 4.11.2 (pulumi/__main__.py, pulumi/Pulumi.yaml, pulumi/requirements.txt, pulumi/.gitignore), using local backend (pulumi login --local) and stack dev.

pulumi preview & pulumi up Summary
Plaintext
Previewing update (dev):
     Type                         Name             Plan
 +   pulumi:pulumi:Stack          lab04-dev        create
 +   ├─ docker:index:RemoteImage  lab4-base-image  create
 +   └─ docker:index:Container    lab4-web         create

Resources:
    + 3 to create
...
Updating (dev):
     Type                         Name             Status
 +   pulumi:pulumi:Stack          lab04-dev        created (15s)
 +   ├─ docker:index:RemoteImage  lab4-base-image  created (0.06s)
 +   └─ docker:index:Container    lab4-web         created (14s)

Outputs:
    public_ip  : "172.17.0.2"
    ssh_command: "docker exec -it lab4-web-pulumi sh"

Resources:
    + 3 created
First-Boot Log & Hostname Proof (lab4-web-pulumi)
Plaintext
hello from 57d9cac99f7a
57d9cac99f7a
4. Terraform vs. Pulumi
Readability: Declarative HCL (main.tf, variables.tf, outputs.tf) makes resource blocks, attributes, and outputs immediately scannable at a glance. Pulumi Python is also clear once you know the SDK, though type hints, Args classes (ContainerLabelArgs), and output .apply(...) callbacks add extra code around resource definitions.

Logic & Loops: Deploying across ["dev", "staging", "prod"] is more natural in Pulumi Python because loops, conditionals, helpers, and lists are standard Python language constructs. HCL supports for_each and count, which work well for flat maps/lists, but nested logic gets verbose compared to Python.

Debugging: Both surfaced clear errors during this lab—Terraform flagged a stale plan file explicitly when state changed, while Pulumi's Python traceback pointed straight to line 15 (commands vs. command on docker.Container). Catching invalid keyword arguments statically or via editor type checking in Python is especially helpful before running preview.

State & Secrets: Terraform stores state in terraform.tfstate (local file by default, or remote backend such as S3/GCS) without encrypting sensitive values inside the state JSON itself, relying on sensitive = true for CLI redaction and backend encryption at rest. Pulumi tracks state in its backend (Pulumi Cloud or local/object storage) and encrypts secret config/state values (pulumi config set --secret / passphrase or KMS provider) by default.

When to Pick Each: Pick Terraform for standard declarative infrastructure teams and CI/CD pipelines where HCL conventions, plan diffs, and .terraform.lock.hcl reproducibility are expected. Pick Pulumi when provisioning involves dynamic loops, shared Python helpers, or tighter integration with application/platform engineering codebases.

5. Lab 5 Prep & Cleanup
Path Selected: Path A — destroyed the Terraform-managed container (lab4-web) and image (docker_image.lab4_base) first, then provisioned and kept the Pulumi-managed container (lab4-web-pulumi, 172.17.0.2) as the single active container for Lab 5 (using docker exec / community.docker.docker connection in Lab 5 since there is no sshd daemon inside the container).

terraform destroy Proof
Plaintext
docker_container.web: Destroying... [id=a135e56095a8b6a29ae86a577686e1e3e1972bbdb87ba6db2c4c13d65ed57c02]
docker_container.web: Destruction complete after 1s
docker_image.lab4_base: Destroying... [id=sha256:168a88cc61bdd95c8f871e3903d4e0a525e340c2b28a70dadd6d1503ecc7c391ubuntu:24.04]
docker_image.lab4_base: Destruction complete after 0s

Destroy complete! Resources: 2 destroyed.
