import pulumi
import pulumi_docker as docker

cfg = pulumi.Config()
my_ip = cfg.get("myIp") or "127.0.0.1"
ssh_pub = cfg.get_secret("sshPublicKey") or ""
instance_ty = cfg.get("instanceType") or "ubuntu:24.04"

image = docker.RemoteImage(
    "lab4-base-image",
    name=instance_ty,
    keep_locally=True,
)

web = docker.Container(
    "lab4-web",
    name="lab4-web-pulumi",
    image=image.name,
    command=[
        "sh",
        "-c",
        "echo \"hello from $(hostname)\" | tee /var/log/lab4-boot.log && sleep infinity",
    ],
    labels=[
        docker.ContainerLabelArgs(label="Name", value="lab4-web"),
        docker.ContainerLabelArgs(label="Env", value="lab4"),
    ],
)

pulumi.export("public_ip", web.network_datas[0].ip_address)
pulumi.export(
    "ssh_command",
    web.name.apply(lambda name: f"docker exec -it {name} sh"),
)
